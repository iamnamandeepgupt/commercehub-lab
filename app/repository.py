"""Order repository contracts and in-memory implementation."""

from typing import Protocol

from app.models import OrderResponse


class OrderRepository(Protocol):
	def save(self, order: dict[str, object]) -> OrderResponse:
		"""Persist an order and return it with its assigned ID."""

	def list_all(self) -> list[OrderResponse]:
		"""Return all persisted orders."""


class InMemoryOrderRepository:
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