import json
import pathlib
import logging
import dreader.config_params

TEST_DATA_DIR = pathlib.Path(__file__).resolve().parent / "data"

_logger = logging.getLogger(__name__)


def test_read_data():
	expected = dreader.config_params.ConfigParams(
		71,
		3.067678262361633,
		dreader.config_params.DipoleOrientation.FREE,
		dreader.config_params.StrainFieldType.ZERO_MEAN,
		4.908211361407665,
	)
	with open(TEST_DATA_DIR / "example-config-params.json") as json_file:

		parsed_dict = json.load(json_file)
		actual = dreader.config_params.dict_to_params(parsed_dict)

		assert actual == expected
