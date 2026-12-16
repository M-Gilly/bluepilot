"""The trailer side view on the turn signal (opendbc sunnypilot/car/ford/bluepilot/trailer_light.py): offered on the
F-150 Lightning only, usable before any car is known, and the lengths it offers stay inside what the panda allows."""
import unittest
from types import SimpleNamespace

from openpilot.selfdrive.ui.bp.lib.vehicle_support import (TRAILER_LIGHT_LENGTH_LABELS, TRAILER_LIGHT_LENGTHS, trailer_light_length_index,
                                                            trailer_light_supported)

LEN_MAX = 9  # tenths of a meter: the panda refuses a longer copy (safety/modes/ford.h FORD_TRLR_LEN_MAX)


class TestTrailerLightSupport(unittest.TestCase):
  def test_lightning_only(self):
    self.assertTrue(trailer_light_supported(None))
    self.assertTrue(trailer_light_supported(SimpleNamespace(carFingerprint="")))
    self.assertTrue(trailer_light_supported(SimpleNamespace(carFingerprint="FORD_F_150_LIGHTNING_MK1")))
    for car in ("FORD_F_150_MK14", "FORD_MUSTANG_MACH_E_MK1", "FORD_EXPEDITION_MK4", "TOYOTA_RAV4"):
      self.assertFalse(trailer_light_supported(SimpleNamespace(carFingerprint=car)), car)

  def test_lengths(self):
    self.assertEqual(len(TRAILER_LIGHT_LENGTHS), len(TRAILER_LIGHT_LENGTH_LABELS))
    self.assertEqual(TRAILER_LIGHT_LENGTHS[0], 0)  # the default, and the shortest
    self.assertEqual(list(TRAILER_LIGHT_LENGTHS), sorted(TRAILER_LIGHT_LENGTHS))
    self.assertLessEqual(max(TRAILER_LIGHT_LENGTHS), LEN_MAX)
    for length, label in zip(TRAILER_LIGHT_LENGTHS, TRAILER_LIGHT_LENGTH_LABELS, strict=True):
      self.assertEqual(label, f"{length / 10:.1f} m")

  def test_length_index(self):
    for i, length in enumerate(TRAILER_LIGHT_LENGTHS):
      self.assertEqual(trailer_light_length_index(length), i)
      self.assertEqual(trailer_light_length_index(str(length).encode()), i)
    self.assertEqual(trailer_light_length_index(None), 0)
    self.assertEqual(trailer_light_length_index(b"x"), 0)
    self.assertEqual(trailer_light_length_index(2), 1)   # a value set elsewhere shows as the next offered one up
    self.assertEqual(trailer_light_length_index(50), len(TRAILER_LIGHT_LENGTHS) - 1)


if __name__ == "__main__":
  unittest.main()
