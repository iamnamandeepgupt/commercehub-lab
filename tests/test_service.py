from app.models import OrderRequest
from app.repository import InMemoryOrderRepository
from app.service import OrderService


def test_calculate_total():
	service = OrderService(InMemoryOrderRepository())
	order = OrderRequest(
		customer_name="Anu",
		items=[
			{"name": "Notebook", "quantity": 2, "unit_price": 50},
			{"name": "Pen", "quantity": 1, "unit_price": 20},
		],
	)

	assert service.calculate_total(order.items) == 120.0


def test_saved_order_can_be_listed():
	service = OrderService(InMemoryOrderRepository())
	order = OrderRequest(
		customer_name="Anu",
		items=[
			{"name": "Notebook", "quantity": 2, "unit_price": 50},
			{"name": "Pen", "quantity": 1, "unit_price": 20},
		],
	)

	saved = service.create_order(order)

	assert saved.order_id == 1
	assert service.list_orders() == [saved]
