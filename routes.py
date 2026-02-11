from models import init_db, get_all_items, insert_item, update_quantity, delete_item
from flask import Blueprint, render_template, request, redirect, url_for
from logger import log_event

main = Blueprint("main", __name__)

@main.route("/", methods=["GET", "POST"])
def home():
    init_db()


    if request.method == "POST":
        name = request.form["name"]
        quantity = request.form["quantity"]
        insert_item(name, quantity)
        log_event(f"New itrm added: name={name}, quantity={quantity}")
        return redirect(url_for("main.home"))

    items = get_all_items()
    log_event("inventory page viewed")
    return render_template("home.html", items=items)

@main.route("/update/<int:item_id>", methods=["POST"])
def update_item(item_id):
    new_quantity = request.form["quantity"]
    update_quantity(item_id, new_quantity)
    log_event(f"Item updated: id={item_id}, new_quantity={new_quantity}")
    return redirect(url_for("main.home"))

@main.route("/delete/<int:item_id>", methods=["POST"])
def delete_item_route(item_id):
    delete_item(item_id)
    log_event(f"Item deleted: id={item_id}")
    return redirect(url_for("main.home"))

@main.route("/add", methods=["POST"])
def add_item():
    name = request.form.get("name")
    quantity = request.form.get("quantity")
    
    if name and quantity:
        insert_item(name, int(quantity))
        log_event(f"Item added: {name}, quantity={quantity}")
    
    return redirect(url_for("main.home"))  # redirect back to home page

