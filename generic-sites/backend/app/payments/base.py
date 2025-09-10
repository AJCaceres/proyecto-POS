from abc import ABC, abstractmethod

class PaymentGateway(ABC):
    @abstractmethod
    def start_payment(self, order):
        raise NotImplementedError()

    @abstractmethod
    def confirm(self, payload):
        raise NotImplementedError()
