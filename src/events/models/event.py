from abc import ABC, abstractmethod


class Event[T](ABC):

    @property
    @abstractmethod
    def id(self) -> str:
        """
        Unique identifier for the event.
        """
        ...

    @property
    @abstractmethod
    def data(self) -> T:
        """
        Data of the event.
        """
        ...
