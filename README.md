# AcxiomProject

A Django-based multi-vendor e-commerce platform designed for managing vendors, products, and customer orders with integrated membership plans and custom item requests.

## 🚀 Key Features

*   **Multi-Vendor System**: Separate roles for Admins, Vendors, and Customers.
*   **Vendor Management**: Vendors can manage their own shop profiles and products.
*   **Product Catalog**: Full product management with image support and stock tracking.
*   **Customer Requests**: Customers can request specific items from vendors.
*   **Membership Plans**: Support for Basic, Standard, and Premium memberships for users and vendors.
*   **Order Management**: Complete checkout flow, order tracking, and delivery information.
*   **Cart System**: Persistent shopping cart for authenticated users.
*   **Admin Dashboard**: Activity logging for administrative actions.

## 🛠️ Tech Stack

*   **Backend**: Django (Python)
*   **Database**: SQLite (default)
*   **Authentication**: Custom User Model

## ⚙️ Setup Instructions

1.  **Clone the Repository**
    ```bash
    git clone <repository-url>
    cd acxiomProject
    ```

2.  **Create Virtual Environment**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install django pillow
    ```

4.  **Run Migrations**
    ```bash
    python manage.py migrate
    ```

5.  **Run Development Server**
    ```bash
    python manage.py runserver
    ```

Access the application at `http://127.0.0.1:8000`.
