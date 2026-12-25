def test_project_status():
    project_name = "Databricks E-commerce Project"

    assert project_name == "Databricks E-commerce Project"


def test_sales_calculation():
    quantity = 2
    price = 55000

    sales = quantity * price

    assert sales == 110000
