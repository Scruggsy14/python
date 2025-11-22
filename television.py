class Television:
    """
    A class for a television object containing functions for a TV remote.
    :var MIN_VOLUME: Minimum value allowed for volume
    :var MAX_VOLUME: Maximum value allowed for volume
    :var MIN_CHANNEL: Minimum value allowed for channel
    :var MAX_CHANNEL: Maximum value allowed for channel
    """
    MIN_VOLUME: int = 0
    MAX_VOLUME: int = 2
    MIN_CHANNEL: int = 0
    MAX_CHANNEL: int = 3

    def __init__(self):
        """
        Method to set default values of television object.
        :var self.muted: Boolean for if TV is muted or not
        :var self.status: Boolean for if TV is powered on or off
        :var self.volume: Volume value
        :var self.channel: Channel value
        """
        self.__muted: bool = False
        self.__status: bool = False
        self.__volume: int = Television.MIN_VOLUME
        self.__channel: int = Television.MIN_CHANNEL

    def power(self):
        """
        Method to toggle power of the TV on or off
        """
        if self.__status:
            self.__status = False
        else: self.__status = True

    def mute(self):
        """
        Method to toggle the mute of the TV on or off
        """
        if self.__status:
            if self.__muted:
                self.__muted = False
            else: self.__muted = True

    def channel_up(self):
        """
        Method to increase the channel value, will wrap around to MIN_CHANNEL if the number exceeds MAX_CHANNEL
        """
        if self.__status:
            if self.__channel < Television.MAX_CHANNEL:
                self.__channel += 1
            else:
                self.__channel = Television.MIN_CHANNEL

    def channel_down(self):
        """
        Method to decrease the channel value, will wrap around to MAX_CHANNEL if the number goes below MIN_CHANNEL
        """
        if self.__status:
            if self.__channel > Television.MIN_CHANNEL:
                self.__channel -= 1
            else:
                self.__channel = Television.MAX_CHANNEL

    def volume_up(self):
        """
        Method to increase the volume value, number will not go past MAX_VOLUME
        """
        if self.__status:
            self.__muted = False
            if self.__volume < Television.MAX_VOLUME:
                self.__volume += 1

    def volume_down(self):
        """
        Method to decrease the volume value, number will not go past MIN_VOLUME
        """
        if self.__status:
            self.__muted = False
            if self.__volume > Television.MIN_VOLUME:
                self.__volume -= 1

    def __str__(self) -> str:
        """
        Method that changes class object output to a formatted string representing Power status, Channel value and Volume value
        :return: Power status, Channel value, Volume value
        """
        if self.__muted:
            return f'Power = {self.__status}, Channel = {self.__channel}, Volume = {Television.MIN_VOLUME}'
        else:
            return f'Power = {self.__status}, Channel = {self.__channel}, Volume = {self.__volume}'