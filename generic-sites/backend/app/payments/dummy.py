from app.payments.base import PaymentGateway

class DummyGateway(PaymentGateway):
    def start_payment(self, order):
        return {'status': 'approved', 'ext_ref': 'DUMMY123', 'amount': order.get('total')}

    def confirm(self, payload):
        return {'status': 'approved', 'ext_ref': payload.get('ext_ref')}
