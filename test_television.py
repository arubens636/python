import pytest
from television import Television


class TestTelevision:
    def setup_method(self):
        self.tv = Television()

    def test_init(self):
        assert str(self.tv) == "Power = False, Channel = 0, Volume = 0"

    def test_power(self):
        # Turn TV on
        self.tv.power()
        assert str(self.tv) == "Power = True, Channel = 0, Volume = 0"

        # Turn TV off
        self.tv.power()
        assert str(self.tv) == "Power = False, Channel = 0, Volume = 0"

    def test_mute(self):
        # Muting while TV is off should have no effect
        self.tv.mute()
        assert str(self.tv) == "Power = False, Channel = 0, Volume = 0"

        # Turn TV on and increase volume, then mute
        self.tv.power()
        self.tv.volume_up()
        assert str(self.tv) == "Power = True, Channel = 0, Volume = 1"

        self.tv.mute()
        assert str(self.tv) == "Power = True, Channel = 0, Volume = 0"

        # Unmuting should restore previous volume
        self.tv.mute()
        assert str(self.tv) == "Power = True, Channel = 0, Volume = 1"

    def test_channel_up(self):
        # Channel up while TV is off should have no effect
        self.tv.channel_up()
        assert str(self.tv) == "Power = False, Channel = 0, Volume = 0"

        # Turn TV on and cycle through channels including wrap-around
        self.tv.power()
        self.tv.channel_up()
        assert str(self.tv) == "Power = True, Channel = 1, Volume = 0"

        self.tv.channel_up()
        assert str(self.tv) == "Power = True, Channel = 2, Volume = 0"

        self.tv.channel_up()
        assert str(self.tv) == "Power = True, Channel = 3, Volume = 0"

        # Wrap from MAX_CHANNEL (3) back to MIN_CHANNEL (0)
        self.tv.channel_up()
        assert str(self.tv) == "Power = True, Channel = 0, Volume = 0"

    def test_channel_down(self):
        # Channel down while TV is off should have no effect
        self.tv.channel_down()
        assert str(self.tv) == "Power = False, Channel = 0, Volume = 0"

        # Turn TV on and wrap from MIN_CHANNEL (0) to MAX_CHANNEL (3)
        self.tv.power()
        self.tv.channel_down()
        assert str(self.tv) == "Power = True, Channel = 3, Volume = 0"

        self.tv.channel_down()
        assert str(self.tv) == "Power = True, Channel = 2, Volume = 0"

        self.tv.channel_down()
        assert str(self.tv) == "Power = True, Channel = 1, Volume = 0"

        self.tv.channel_down()
        assert str(self.tv) == "Power = True, Channel = 0, Volume = 0"

    def test_volume_up(self):
        # Volume up while TV is off should have no effect
        self.tv.volume_up()
        assert str(self.tv) == "Power = False, Channel = 0, Volume = 0"

        # Turn TV on and increase volume up to MAX_VOLUME (2)
        self.tv.power()
        self.tv.volume_up()
        assert str(self.tv) == "Power = True, Channel = 0, Volume = 1"

        self.tv.volume_up()
        assert str(self.tv) == "Power = True, Channel = 0, Volume = 2"

        # Should remain clamped at MAX_VOLUME (2)
        self.tv.volume_up()
        assert str(self.tv) == "Power = True, Channel = 0, Volume = 2"

        # Calling volume_up while muted should unmute and adjust volume
        self.tv.volume_down()
        self.tv.mute()
        assert str(self.tv) == "Power = True, Channel = 0, Volume = 0"
        self.tv.volume_up()
        assert str(self.tv) == "Power = True, Channel = 0, Volume = 2"

    def test_volume_down(self):
        # Volume down while TV is off should have no effect
        self.tv.volume_down()
        assert str(self.tv) == "Power = False, Channel = 0, Volume = 0"

        # Turn TV on; volume_down at MIN_VOLUME (0) stays at 0
        self.tv.power()
        self.tv.volume_down()
        assert str(self.tv) == "Power = True, Channel = 0, Volume = 0"

        # Increase to 2, mute, then call volume_down (should unmute and step down to 1)
        self.tv.volume_up()
        self.tv.volume_up()
        self.tv.mute()
        assert str(self.tv) == "Power = True, Channel = 0, Volume = 0"

        self.tv.volume_down()
        assert str(self.tv) == "Power = True, Channel = 0, Volume = 1"

        self.tv.volume_down()
        assert str(self.tv) == "Power = True, Channel = 0, Volume = 0"

        # Should remain clamped at MIN_VOLUME (0)
        self.tv.volume_down()
        assert str(self.tv) == "Power = True, Channel = 0, Volume = 0"