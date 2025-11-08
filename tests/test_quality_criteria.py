import unittest

from industrial_automation.domain.quality_criteria import QualityCriteria


class QualityCriteriaTests(unittest.TestCase):
    def test_normalization_and_validation(self) -> None:
        criteria = QualityCriteria.create(95, 105, [" Azul", "verde", "AZUL"], 10, 20)

        self.assertEqual(criteria.weight_range, (95, 105))
        self.assertEqual(criteria.length_range, (10, 20))
        self.assertEqual(criteria.allowed_colors, ("azul", "verde"))

        self.assertTrue(criteria.is_weight_valid(100))
        self.assertFalse(criteria.is_weight_valid(94.9))
        self.assertTrue(criteria.is_color_valid("AzUl"))
        self.assertFalse(criteria.is_color_valid("vermelho"))
        self.assertTrue(criteria.is_length_valid(15))
        self.assertFalse(criteria.is_length_valid(9.9))


if __name__ == "__main__":
    unittest.main()
