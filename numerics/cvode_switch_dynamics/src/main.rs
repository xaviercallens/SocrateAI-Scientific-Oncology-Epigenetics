//! Dynamics of the three-state methylation mean field (program/MODEL.md) under a scaling theta of the four
//! methylation rates, integrated with CVODE/BDF (rusty-SUNDIALS @ 122b6e8), and checked at every output time
//! against statements proved in Lean. Written by a language model; not reviewed by a human.
//! In silico simulation of model equations: nothing here is a statement about a cell or a patient.
//!
//! Checks (a failed check is a solver or transcription error, not a property of the model):
//!   C1 simplex      u, m, h >= -TOL_INV at every output time          (lean/MethylationInvariance.lean, inward_*)
//!   C2 velocity     -(k1+a) <= du/dt <= k3+c and -(k4+d) <= dm/dt <= k2+b   (F1_bounds, F2_bounds)
//!   C3 witness      theta = 1: the two trajectories end at P_lo = (1/2, 1/20) and P_hi = (1/10, 1/2)
//!                                                                      (MethylationSwitch.lean, witness_steady)
//!   C4 uniqueness   theta <= 2/3: if both trajectories end at a steady state with u > 0, they end at the same one
//!                                                                      (MethylationThreshold.lean, unique_low_writer)
//! Prints CSV to stdout and a summary to stderr; exit code 1 if any check fails.

use cvode::{Cvode, Method, Task};
use nvector::SerialVector;

const K1: f64 = 5243.0;
const K2: f64 = 360.0;
const K3: f64 = 2205.0;
const K4: f64 = 4014.0;
const A: f64 = 14210.0;
const B: f64 = 11520.0;
const C: f64 = 8820.0;
const D: f64 = 8820.0;

// Output times are served by interpolation (OneStep + get_dky), not by Task::Normal: in this solver version
// Task::Normal shortens the step to land on each output time and rescales the history, and with 200 output times
// that made the error test fail at rtol 1e-8 and tighter (diagnosis in results/switch_dynamics_20261212_log.txt).
const RTOL: f64 = 1e-10;
const ATOL: f64 = 1e-13;
const T_END: f64 = 1.0; // slowest rates are of order 1e2 to 1e3 per unit time
const N_OUT: usize = 200;
const TOL_INV: f64 = 1e-9; // tolerated excursion outside the simplex
const TOL_STEADY: f64 = 1e-9; // |velocity| / (sum of rates) below which the end point counts as steady
const TOL_SAME: f64 = 1e-8; // distance below which two end points count as the same state

fn field(th: f64, u: f64, m: f64) -> (f64, f64) {
    let h = 1.0 - u - m;
    (
        (K3 + C * u) * h - (th * K1 + th * A * m) * u,
        (th * K2 + th * B * m) * h - (K4 + D * u) * m,
    )
}

struct Run {
    u: f64,
    m: f64,
    min_coord: f64,
    vel_ok: bool,
    resid: f64,
    steps: usize,
}

fn integrate(th: f64, u0: f64, m0: f64, label: &str) -> Result<Run, cvode::CvodeError> {
    let rhs = move |_t: f64, y: &[f64], ydot: &mut [f64]| -> Result<(), String> {
        let (f1, f2) = field(th, y[0], y[1]);
        ydot[0] = f1;
        ydot[1] = f2;
        Ok(())
    };
    let y0 = SerialVector::from_slice(&[u0, m0]);
    let mut solver = Cvode::builder(Method::Bdf)
        .rtol(RTOL)
        .atol(ATOL)
        .max_steps(5_000_000)
        .jacobian(move |_t, y, j| {
            let (u, m) = (y[0], y[1]);
            let h = 1.0 - u - m;
            // cols[j][i] = d f_i / d y_j
            j.cols[0][0] = C * h - (K3 + C * u) - (th * K1 + th * A * m);
            j.cols[0][1] = -(th * K2 + th * B * m) - D * m;
            j.cols[1][0] = -(K3 + C * u) - th * A * u;
            j.cols[1][1] = th * B * h - (th * K2 + th * B * m) - (K4 + D * u);
            Ok(())
        })
        .build(rhs, 0.0, y0)?;
    let (mut u, mut m) = (u0, m0);
    let mut min_coord = u0.min(m0).min(1.0 - u0 - m0);
    let mut vel_ok = true;
    for i in 1..=N_OUT {
        // geometric output times: dense at the start, where the motion is fast
        let tout = T_END * (10f64).powf(-6.0 * (1.0 - i as f64 / N_OUT as f64));
        while solver.t() < tout {
            solver.solve(tout, Task::OneStep)?;
        }
        let mut yo = [0.0f64; 2];
        solver.get_dky(tout, 0, &mut yo)?;
        let (t, uu, mm) = (tout, yo[0], yo[1]);
        u = uu;
        m = mm;
        min_coord = min_coord.min(u).min(m).min(1.0 - u - m);
        let (f1, f2) = field(th, u, m);
        let slack = 1e-6;
        if !(f1 >= -(th * K1 + th * A) - slack && f1 <= K3 + C + slack
            && f2 >= -(K4 + D) - slack && f2 <= th * K2 + th * B + slack)
        {
            vel_ok = false;
        }
        println!("{th:.6},{label},{t:.9e},{u:.15e},{m:.15e},{f1:.6e},{f2:.6e}");
    }
    let (f1, f2) = field(th, u, m);
    let scale = K1 + K2 + K3 + K4 + A + B + C + D;
    Ok(Run { u, m, min_coord, vel_ok, resid: f1.abs().max(f2.abs()) / scale, steps: solver.num_steps() as usize })
}

fn main() -> Result<(), cvode::CvodeError> {
    let thetas = [1.03, 1.0, 0.97, 0.95, 0.9, 0.85, 0.8, 0.75, 0.7, 2.0 / 3.0, 0.6, 0.5, 0.35, 0.2];
    println!("theta,start,t,u,m,dudt,dmdt");
    eprintln!("theta     end_from_low_start (u, m)        end_from_high_start (u, m)       distance   states  min_coord   steps");
    let mut failures: Vec<String> = Vec::new();
    for th in thetas {
        // start near the unmethylated corner and near the methylated corner
        let lo = integrate(th, 0.90, 0.05, "low")?;
        let hi = integrate(th, 0.05, 0.90, "high")?;
        let dist = ((lo.u - hi.u).powi(2) + (lo.m - hi.m).powi(2)).sqrt();
        let n_states = if dist < TOL_SAME { 1 } else { 2 };
        let min_coord = lo.min_coord.min(hi.min_coord);
        eprintln!(
            "{th:<9.6} ({:.9}, {:.9})   ({:.9}, {:.9})   {dist:.3e}  {n_states}       {min_coord:+.2e}   {}",
            lo.u, lo.m, hi.u, hi.m, lo.steps + hi.steps
        );
        if min_coord < -TOL_INV {
            failures.push(format!("C1 simplex: theta {th}: coordinate {min_coord:e}"));
        }
        if !(lo.vel_ok && hi.vel_ok) {
            failures.push(format!("C2 velocity bounds: theta {th}"));
        }
        let steady = lo.resid < TOL_STEADY && hi.resid < TOL_STEADY;
        if !steady {
            failures.push(format!("end point not steady: theta {th}: residuals {:e} {:e}", lo.resid, hi.resid));
        }
        if th == 1.0 {
            let d_lo = ((lo.u - 0.5).powi(2) + (lo.m - 0.05).powi(2)).sqrt();
            let d_hi = ((hi.u - 0.1).powi(2) + (hi.m - 0.5).powi(2)).sqrt();
            eprintln!("          theta = 1: distance to P_lo {d_lo:.3e}, to P_hi {d_hi:.3e}");
            if d_lo > TOL_SAME || d_hi > TOL_SAME {
                failures.push(format!("C3 witness: distances {d_lo:e} {d_hi:e}"));
            }
        }
        if th <= 2.0 / 3.0 && steady && lo.u > 0.0 && hi.u > 0.0 && n_states != 1 {
            failures.push(format!("C4 uniqueness: theta {th}: two distinct steady end points, distance {dist:e}"));
        }
    }
    if failures.is_empty() {
        eprintln!("CHECKS: all passed (C1 simplex, C2 velocity bounds, C3 witness at theta = 1, C4 uniqueness for theta <= 2/3)");
        Ok(())
    } else {
        for f in &failures {
            eprintln!("CHECK FAILED: {f}");
        }
        std::process::exit(1);
    }
}
