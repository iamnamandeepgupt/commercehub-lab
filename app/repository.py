"""In-memory order storage."""

from app.models import OrderResponse


class OrderRepository:
	def __init__(self) -> None:
		self._orders: list[OrderResponse] = []
		self._next_id = 1

	def save(self, order: dict[str, object]) -> OrderResponse:
		saved_order = OrderResponse.model_validate(
			{**order, "order_id": self._next_id}
		)
		self._orders.append(saved_order)
		self._next_id += 1
		return saved_order

	def list_all(self) -> list[OrderResponse]:
		return list(self._orders)