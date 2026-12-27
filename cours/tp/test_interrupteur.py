import interrupteur
import pytest


def test_vitesse_stationary_zero():
    """vitesse doit être 0 aux états stationnaires 0, 1/4 et 3/4."""
    assert interrupteur.vitesse(0.0) == 0.0
    assert interrupteur.vitesse(0.25) == pytest.approx(0.0, abs=1e-9)
    assert interrupteur.vitesse(0.75) == pytest.approx(0.0, abs=1e-9)


def test_vitesse_signs():
    """vitesse doit avoir le bon signe entre les états stationnaires."""
    # entre 0 et 1/4 : attractif vers 0 => vitesse < 0
    assert interrupteur.vitesse(0.1) < 0
    # entre 1/4 et 3/4 : attractif vers 3/4 => vitesse > 0
    assert interrupteur.vitesse(0.5) > 0
    # entre 3/4 et 1 : attractif vers 3/4 => vitesse < 0
    assert interrupteur.vitesse(0.9) < 0


def test_vitesse_at_m_1():
    """vitesse(m=1) doit être -3 avec les paramètres par défaut."""
    assert interrupteur.vitesse(1.0) == pytest.approx(-3.0, abs=1e-9)


def test_trajectoire_threshold():
    """trajectoire converge vers 3/4 si on commence au-dessus du seuil (0.25)."""
    m_final = interrupteur.trajectoire(0.8)
    assert m_final == pytest.approx(0.75, abs=1e-6)


def test_trajectoire_below_threshold():
    """trajectoire converge vers 0 si on commence en dessous du seuil (0.25)."""
    m_final = interrupteur.trajectoire(0.2)
    assert m_final == pytest.approx(0.0, abs=1e-6)


def test_trajectoire_weak_enzyme():
    """Avec a=11 (<12), l'état allumé n'existe plus : on doit finir à 0."""
    m_final = interrupteur.trajectoire(0.75, a=11.0, t_fin=400.0, dt=0.01)
    assert m_final == pytest.approx(0.0, abs=1e-3)
