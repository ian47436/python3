class Television:
        MIN_VOLUME = 0
        MAX_VOLUME = 2
        MIN_CHANNEL = 0
        MAX_CHANNEL = 3

        def __init__(self) -> None:
                """
                Method to create the television variables.
                """
                self.__status = False
                self.__muted = False
                self.__volume = Television.MIN_VOLUME
                self.__channel = Television.MIN_CHANNEL

        def power(self) -> None:
                """
                Method to toggle the power on/off.
                """
                self.__status = not self.__status

        def mute(self) -> None:
                """
                Method to toggle the mute status.
                """
                if self.__status:
                        self.__muted = not self.__muted

        def channel_up(self) -> None:
                """
                Method to increase the channel with wrap-around.
                """
                if self.__status:
                        if self.__channel < Television.MAX_CHANNEL:
                                self.__channel += 1
                        else:
                                self.__channel = Television.MIN_CHANNEL

        def channel_down(self) -> None:
                """
                Method to decrease the channel with wrap-around.
                """
                if self.__status:
                        if self.__channel > Television.MIN_CHANNEL:
                                self.__channel -= 1
                        else:
                                self.__channel = Television.MAX_CHANNEL

        def volume_up(self) -> None:
                """
                Method to increase the volume.
                """
                if self.__status:
                        self.__muted = False
                        if self.__volume < Television.MAX_VOLUME:
                                self.__volume += 1

        def volume_down(self) -> None:
                """
                Method to decrease the volume.
                """
                if self.__status:
                        self.__muted = False
                        if self.__volume > Television.MIN_VOLUME:
                                self.__volume -= 1

        def __str__(self) -> str:
                """
                Method to return the TV status.
                """
                return f'Power = {self.__status}, Channel = {self.__channel}, Volume = {self.__volume}'
