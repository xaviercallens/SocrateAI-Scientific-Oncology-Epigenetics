//! G2.2 — CVODE (Rust port, rusty-SUNDIALS @ 122b6e8) on the mean-field
//! methylation model of program/MODEL.md at the constants of data/witness.json.
//! Prints CSV: trajectory,rtol,t,u,m (17 significant digits).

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

fn main() -> Result<(), cvode::CvodeError> {
    let starts = [("T_lo", 8.0 / 25.0, 9.0 / 50.0), ("T_hi", 7.0 / 25.0, 11.0 / 50.0)];
    println!("trajectory,rtol,t,u,m,steps,rhs_evals");
    for (name, u0, m0) in starts {
        for rtol in [1e-4, 1e-6, 1e-8] {
            let rhs = |_t: f64, y: &[f64], ydot: &mut [f64]| -> Result<(), String> {
                let (u, m) = (y[0], y[1]);
                let h = 1.0 - u - m;
                ydot[0] = (K3 + C * u) * h - (K1 + A * m) * u;
                ydot[1] = (K2 + B * m) * h - (K4 + D * u) * m;
                Ok(())
            };
            let y0 = SerialVector::from_slice(&[u0, m0]);
            let mut solver = Cvode::builder(Method::Bdf)
                .rtol(rtol)
                .atol(rtol / 1000.0)
                .max_steps(1_000_000)
                .jacobian(|_t, y, j| {
                    let (u, m) = (y[0], y[1]);
                    let h = 1.0 - u - m;
                    // cols[j][i] = d f_i / d y_j
                    j.cols[0][0] = C * h - (K3 + C * u) - (K1 + A * m);
                    j.cols[0][1] = -(K2 + B * m) - D * m;
                    j.cols[1][0] = -(K3 + C * u) - A * u;
                    j.cols[1][1] = B * h - (K2 + B * m) - (K4 + D * u);
                    Ok(())
                })
                .build(rhs, 0.0, y0)?;
            for i in 1..=10 {
                let tout = 0.002 * (i as f64);
                let (t, u, m) = {
                    let (t, y) = solver.solve(tout, Task::Normal)?;
                    (t, y[0], y[1])
                };
                println!(
                    "{name},{rtol:e},{t:.17e},{u:.17e},{m:.17e},{},{}",
                    solver.num_steps(),
                    solver.num_rhs_evals()
                );
            }
        }
    }
    Ok(())
}
