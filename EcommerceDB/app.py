from flask import Flask, render_template, request, redirect
from config import supabase


app = Flask(__name__)


# Show Products
@app.route("/")
def products():

    response = (
        supabase
        .table("products")
        .select("*")
        .execute()
    )

    products = response.data

    return render_template(
        "products.html",
        products=products
    )


# Add Product Page
@app.route("/add", methods=["GET", "POST"])
def add_product():

    if request.method == "POST":

        product = {

            "product_name": request.form["product_name"],

            "price": request.form["price"],

            "stock": request.form["stock"],

            "description": request.form["description"]

        }

        supabase.table("products").insert(product).execute()

        return redirect("/")

    return render_template("add_product.html")


@app.route("/edit/<id>", methods=["GET", "POST"])
def edit_product(id):

    if request.method == "POST":

        data = {

            "product_name": request.form["product_name"],

            "price": request.form["price"],

            "stock": request.form["stock"],

            "description": request.form["description"]

        }

        supabase.table("products")\
            .update(data)\
            .eq("product_id", id)\
            .execute()

        return redirect("/")

    response = (
        supabase
        .table("products")
        .select("*")
        .eq("product_id", id)
        .execute()
    )

    product = response.data[0]

    return render_template(
        "edit_product.html",
        product=product
    )


@app.route("/delete/<id>")
def delete_product(id):

    supabase.table("products")\
        .delete()\
        .eq("product_id", id)\
        .execute()

    return redirect("/")


# customer
@app.route("/customers")
def customers():

    response = (
        supabase
        .table("customers")
        .select("*")
        .execute()
    )

    customers = response.data

    return render_template(
        "customers.html",
        customers=customers
    )


@app.route("/add_customer", methods=["GET", "POST"])
def add_customer():

    if request.method == "POST":

        data = {

            "customer_name":
            request.form["customer_name"],


            "email":
            request.form["email"],


            "phone":
            request.form["phone"],


            "address":
            request.form["address"]

        }

        supabase.table("customers")\
            .insert(data)\
            .execute()

        return redirect("/customers")

    return render_template(
        "add_customer.html"
    )


@app.route("/edit_customer/<id>", methods=["GET", "POST"])
def edit_customer(id):

    if request.method == "POST":

        data = {

            "customer_name":
            request.form["customer_name"],


            "email":
            request.form["email"],


            "phone":
            request.form["phone"],


            "address":
            request.form["address"]

        }

        supabase.table("customers")\
            .update(data)\
            .eq("customer_id", id)\
            .execute()

        return redirect("/customers")

    response = (
        supabase
        .table("customers")
        .select("*")
        .eq("customer_id", id)
        .execute()
    )

    customer = response.data[0]

    return render_template(
        "edit_customer.html",
        customer=customer
    )


@app.route("/delete_customer/<id>")
def delete_customer(id):

    supabase.table("customers")\
        .delete()\
        .eq("customer_id", id)\
        .execute()

    return redirect("/customers")

# order


@app.route("/orders")
def orders():

    response = (
        supabase
        .table("orders")
        .select("*")
        .execute()
    )

    orders = response.data

    return render_template(
        "orders.html",
        orders=orders
    )


@app.route("/add_order", methods=["GET", "POST"])
def add_order():

    if request.method == "POST":

        data = {

            "customer_id":
            request.form["customer_id"],


            "status":
            request.form["status"],


            "total_amount":
            request.form["total_amount"]

        }

        supabase.table("orders")\
            .insert(data)\
            .execute()

        return redirect("/orders")

    return render_template(
        "add_order.html"
    )


@app.route("/delete_order/<id>")
def delete_order(id):

    supabase.table("orders")\
        .delete()\
        .eq("order_id", id)\
        .execute()

    return redirect("/orders")


@app.route("/edit_order/<id>", methods=["GET", "POST"])
def edit_order(id):

    if request.method == "POST":

        data = {

            "status":
            request.form["status"],


            "total_amount":
            request.form["total_amount"]

        }

        supabase.table("orders")\
            .update(data)\
            .eq("order_id", id)\
            .execute()

        return redirect("/orders")

    response = (
        supabase
        .table("orders")
        .select("*")
        .eq("order_id", id)
        .execute()
    )

    order = response.data[0]

    return render_template(
        "edit_order.html",
        order=order
    )


if __name__ == "__main__":

    app.run(debug=True)
