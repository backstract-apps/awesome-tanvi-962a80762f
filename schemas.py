from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Addresses(BaseModel):
    user_id: int
    recipient_name: str
    street_line1: str
    street_line2: Optional[str]=None
    city: str
    state_province: str
    postal_code: str
    country_code: str
    is_default: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadAddresses(BaseModel):
    user_id: int
    recipient_name: str
    street_line1: str
    street_line2: Optional[str]=None
    city: str
    state_province: str
    postal_code: str
    country_code: str
    is_default: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class CartItems(BaseModel):
    user_id: int
    product_id: int
    quantity: int
    product_variant: Optional[str]=None
    saved_for_later: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadCartItems(BaseModel):
    user_id: int
    product_id: int
    quantity: int
    product_variant: Optional[str]=None
    saved_for_later: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class OrderItems(BaseModel):
    order_id: int
    product_id: int
    quantity: int
    unit_price: float
    product_variant: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadOrderItems(BaseModel):
    order_id: int
    product_id: int
    quantity: int
    unit_price: float
    product_variant: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Payments(BaseModel):
    order_id: int
    payment_gateway: Optional[str]=None
    transaction_id: Optional[str]=None
    amount: float
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadPayments(BaseModel):
    order_id: int
    payment_gateway: Optional[str]=None
    transaction_id: Optional[str]=None
    amount: float
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Products(BaseModel):
    seller_id: int
    title: str
    description: Optional[str]=None
    category_name: Optional[str]=None
    price: float
    stock_quantity: Optional[Union[int, float]]=None
    image_urls: Optional[str]=None
    average_rating: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadProducts(BaseModel):
    seller_id: int
    title: str
    description: Optional[str]=None
    category_name: Optional[str]=None
    price: float
    stock_quantity: Optional[Union[int, float]]=None
    image_urls: Optional[str]=None
    average_rating: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Reviews(BaseModel):
    product_id: int
    user_id: int
    rating: int
    review_title: Optional[str]=None
    review_body: Optional[str]=None
    verified_purchase: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadReviews(BaseModel):
    product_id: int
    user_id: int
    rating: int
    review_title: Optional[str]=None
    review_body: Optional[str]=None
    verified_purchase: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ShopOrders(BaseModel):
    buyer_id: int
    shipping_address_id: int
    order_status: Optional[str]=None
    payment_status: Optional[str]=None
    payment_method: Optional[str]=None
    total_amount: float
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadShopOrders(BaseModel):
    buyer_id: int
    shipping_address_id: int
    order_status: Optional[str]=None
    payment_status: Optional[str]=None
    payment_method: Optional[str]=None
    total_amount: float
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserProfiles(BaseModel):
    user_id: int
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadUserProfiles(BaseModel):
    user_id: int
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostReviews(BaseModel):
    product_id: int = Field(...)
    user_id: int = Field(...)
    rating: int = Field(...)
    review_title: Optional[str]=None
    review_body: Optional[str]=None
    verified_purchase: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutReviewsId(BaseModel):
    id: str = Field(..., max_length=100)
    product_id: int = Field(...)
    user_id: int = Field(...)
    rating: int = Field(...)
    review_title: Optional[str]=None
    review_body: Optional[str]=None
    verified_purchase: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserProfiles(BaseModel):
    user_id: int = Field(...)
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: int = Field(...)
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPayments(BaseModel):
    order_id: int = Field(...)
    payment_gateway: Optional[str]=None
    transaction_id: Optional[str]=None
    amount: Any = Field(...)
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPaymentsId(BaseModel):
    id: str = Field(..., max_length=100)
    order_id: int = Field(...)
    payment_gateway: Optional[str]=None
    transaction_id: Optional[str]=None
    amount: Any = Field(...)
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAddresses(BaseModel):
    user_id: int = Field(...)
    recipient_name: str = Field(..., max_length=255)
    street_line1: str = Field(..., max_length=255)
    street_line2: Optional[str]=None
    city: str = Field(..., max_length=100)
    state_province: str = Field(..., max_length=100)
    postal_code: str = Field(..., max_length=20)
    country_code: str = Field(..., max_length=10)
    is_default: Optional[int]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAddressesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: int = Field(...)
    recipient_name: str = Field(..., max_length=255)
    street_line1: str = Field(..., max_length=255)
    street_line2: Optional[str]=None
    city: str = Field(..., max_length=100)
    state_province: str = Field(..., max_length=100)
    postal_code: str = Field(..., max_length=20)
    country_code: str = Field(..., max_length=10)
    is_default: Optional[int]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostShopOrders(BaseModel):
    buyer_id: int = Field(...)
    shipping_address_id: int = Field(...)
    order_status: Optional[str]=None
    payment_status: Optional[str]=None
    payment_method: Optional[str]=None
    total_amount: Any = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutShopOrdersId(BaseModel):
    id: str = Field(..., max_length=100)
    buyer_id: int = Field(...)
    shipping_address_id: int = Field(...)
    order_status: Optional[str]=None
    payment_status: Optional[str]=None
    payment_method: Optional[str]=None
    total_amount: Any = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProducts(BaseModel):
    seller_id: int = Field(...)
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    category_name: Optional[str]=None
    price: Any = Field(...)
    stock_quantity: Optional[int]=None
    image_urls: Optional[str]=None
    average_rating: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductsId(BaseModel):
    id: str = Field(..., max_length=100)
    seller_id: Union[int, float] = Field(...)
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    category_name: Optional[str]=None
    price: Any = Field(...)
    stock_quantity: Optional[Union[int, float]]=None
    image_urls: Optional[str]=None
    average_rating: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCartItems(BaseModel):
    user_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)
    quantity: Union[int, float] = Field(...)
    product_variant: Optional[str]=None
    saved_for_later: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCartItemsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)
    quantity: Union[int, float] = Field(...)
    product_variant: Optional[str]=None
    saved_for_later: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrderItems(BaseModel):
    order_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)
    quantity: Union[int, float] = Field(...)
    unit_price: Any = Field(...)
    product_variant: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrderItemsId(BaseModel):
    id: str = Field(..., max_length=100)
    order_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)
    quantity: Union[int, float] = Field(...)
    unit_price: Any = Field(...)
    product_variant: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetPaymentsIdQueryParams(BaseModel):
    """Query parameter validation for get_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReviewsIdQueryParams(BaseModel):
    """Query parameter validation for get_reviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReviewsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePaymentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAddressesIdQueryParams(BaseModel):
    """Query parameter validation for get_addresses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAddressesIdQueryParams(BaseModel):
    """Query parameter validation for delete_addresses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetShopOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_shop_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteShopOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_shop_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProductsIdQueryParams(BaseModel):
    """Query parameter validation for get_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductsIdQueryParams(BaseModel):
    """Query parameter validation for delete_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCartItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_cart_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCartItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_cart_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
