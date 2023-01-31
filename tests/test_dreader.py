from dreader import __version__
import dreader


def test_version():
	assert dreader.get_version() == __version__
