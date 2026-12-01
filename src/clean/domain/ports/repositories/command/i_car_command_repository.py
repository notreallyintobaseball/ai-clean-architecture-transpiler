import abc

from clean.domain.entity.car import Car


class ICarCommandRepository(abc.ABC):
    @abc.abstractmethod
    def upsert(self, entity: Car):
        pass
