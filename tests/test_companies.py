import pytest

from src.companies import detect_companies, normalize


@pytest.mark.parametrize("q, expected", [
    ("Quel est le chiffre d'affaires de Safran en 2025 ?", ["Safran"]),
    ("Quel est le résultat net de BNP Paribas ?", ["BNP Paribas"]),
    ("Quelle est la production de TotalEnergies ?", ["TotalEnergies"]),
    ("Combien de salariés chez Schneider ?", ["Schneider Electric"]),
    ("Les ventes de Moët Hennessy et de Sephora", ["LVMH"]),
    ("Compare la marge de Schneider Electric et celle de Safran", ["Schneider Electric", "Safran"]),
    ("LVMH, BNP et TotalEnergies : quel groupe verse le plus gros dividende ?", ["LVMH", "BNP Paribas", "TotalEnergies"]),
    ("Quel est le dividende par action proposé au titre de 2025 ?", []),
])
def test_detect(q, expected):
    assert detect_companies(q) == expected


def test_total_alone_is_not_totalenergies():
    assert detect_companies("Quel est le total des capitaux propres de LVMH ?") == ["LVMH"]
    assert detect_companies("Quel est le montant total des dépenses ?") == []


def test_whole_words_case_and_accents():
    assert detect_companies("SAFRAN") == ["Safran"]
    assert detect_companies("safranier, bnpx") == []  # pas de correspondance partielle
    assert normalize("Moët & Chandon’s") == "moet chandon s"


def test_company_counted_once():
    assert detect_companies("Safran ... encore Safran") == ["Safran"]
