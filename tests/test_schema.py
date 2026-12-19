import unittest
from omega_spectrum.schema import validate_record, validate_registry, REQUIRED_FIELDS
class SchemaTests(unittest.TestCase):
 def test_registry(self):
  r={"schema_version":"1","coverage":[{"band":"gamma","frequency_min_hz":3e19,"frequency_max_hz":None}],"required_fields":sorted(REQUIRED_FIELDS)}; self.assertEqual(validate_registry(r),[])
 def test_bad_registry(self):
  r={"schema_version":"1","coverage":[{"band":"x","frequency_min_hz":0,"frequency_max_hz":2},{"band":"x","frequency_min_hz":1,"frequency_max_hz":0}],"required_fields":["frequency_hz"]}; self.assertTrue(validate_registry(r))
 def test_missing_fields(self): self.assertGreater(len(validate_record({})),10)
 def test_record(self):
  r={k:"unspecified" for k in REQUIRED_FIELDS}; r.update({"frequency_hz":1e6,"bandwidth_hz":0,"pulse_duration_s":0,"peak_intensity_w_m2":0,"incident_energy_j":0,"absorbed_energy_j_or_unknown":"unknown","photon_number_or_not_applicable":"not_applicable","result_status":"pilot"}); self.assertEqual(validate_record(r),[])
 def test_invalid_record(self):
  r={k:"x" for k in REQUIRED_FIELDS}; r.update({"frequency_hz":float("nan"),"result_status":"maybe"}); self.assertTrue(validate_record(r))
if __name__=="__main__": unittest.main()
