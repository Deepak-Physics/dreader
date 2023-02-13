import pathlib
import logging
from dreader.summary import read_all_rows
from dreader.summary.csv_read import SummaryRow
from dreader.config_params import DipoleOrientation, StrainFieldType

TEST_DATA_DIR = pathlib.Path(__file__).resolve().parent / "data"

_logger = logging.getLogger(__name__)


def test_one_line_summary_read():
	expected = SummaryRow(
		config_seed=1,
		sample_index=2,
		temperature=3,
		orientation=DipoleOrientation.FIXED_Z,
		pfixexp=3.2,
		avg_filled=10,
		total_slots=15,
		strain_field=0.031,
		strain_field_type=StrainFieldType.NON_ZERO_MEAN,
		cumulative_prob_from_zero_temp=1.033563403972855812836927194e-7,
	)

	with open(TEST_DATA_DIR / "example_one_line_summary.csv") as json_file:

		parsed_rows = read_all_rows(json_file)
		assert len(parsed_rows) == 1, "should have had exactly one row in file"

		actual = parsed_rows[0]

		assert actual == expected
