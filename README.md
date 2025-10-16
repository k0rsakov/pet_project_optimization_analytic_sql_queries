# Оптимизация аналитических SQL-запросов

## О видео

## О проекте

Источник данных – [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

Модель данных:

```mermaid
erDiagram

    olist_orders_dataset {
        string order_id
        string customer_id
        string order_status
        datetime order_purchase_timestamp
        datetime order_approved_at
        datetime order_delivered_carrier_date
        datetime order_delivered_customer_date
        datetime order_estimated_delivery_date
    }

    olist_order_items_dataset {
        string order_id
        string product_id
        string seller_id
        integer order_item_id
        float price
        float freight_value
    }

    olist_order_payments_dataset {
        string order_id
        integer payment_sequential
        string payment_type
        integer payment_installments
        float payment_value
    }

    olist_order_reviews_dataset {
        string review_id
        string order_id
        integer review_score
        datetime review_creation_date
        datetime review_answer_timestamp
    }

    olist_customers_dataset {
        string customer_id
        string customer_unique_id
        string customer_zip_code_prefix
        string customer_city
        string customer_state
    }

    olist_sellers_dataset {
        string seller_id
        string seller_zip_code_prefix
        string seller_city
        string seller_state
    }

    olist_products_dataset {
        string product_id
        string product_category_name
        integer product_name_length
        integer product_description_length
        integer product_photos_qty
        float product_weight_g
        float product_length_cm
        float product_height_cm
        float product_width_cm
    }

    olist_geolocation_dataset {
        string geolocation_zip_code_prefix
        float geolocation_lat
        float geolocation_lng
        string geolocation_city
        string geolocation_state
    }

    product_category_name_translation {
        string product_category_name
        string product_category_name_english
    }

    %% --- Связи между таблицами ---
    %% Центральная таблица заказов
    olist_orders_dataset ||--o{ olist_order_items_dataset : "order_id"
    olist_orders_dataset ||--o{ olist_order_payments_dataset : "order_id"
    olist_orders_dataset ||--o{ olist_order_reviews_dataset : "order_id"
    olist_orders_dataset }o--|| olist_customers_dataset : "customer_id"

    %% Order items — товары, продавцы и продукты
    olist_order_items_dataset }o--|| olist_products_dataset : "product_id"
    olist_order_items_dataset }o--|| olist_sellers_dataset : "seller_id"

    %% Геолокация: связывает zip_code_prefix покупателей и продавцов
    olist_customers_dataset }o--|| olist_geolocation_dataset : "customer_zip_code_prefix → geolocation_zip_code_prefix"
    olist_sellers_dataset }o--|| olist_geolocation_dataset : "seller_zip_code_prefix → geolocation_zip_code_prefix"

    %% Переводы категорий
    olist_products_dataset }o--|| product_category_name_translation : "product_category_name"
```
## Настройка окружения и загрузка данных

```bash
python3.12 -m venv venv && \
source venv/bin/activate && \
pip install --upgrade pip && \
pip install poetry && \
poetry lock && \
poetry install
```
