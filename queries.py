from sqlalchemy import create_engine, select, func, desc
from sqlalchemy.orm import Session
from datetime import datetime
from orm import Track, Album, Customer, Invoice, InvoiceItem


# db connection
engine = create_engine("sqlite:///chinook.db")

# open session
with Session(engine) as session:
    # query
    stmt = select(Invoice.InvoiceDate, Invoice.BillingAddress).where(
        Invoice.BillingCountry == "Canada",
        Invoice.InvoiceDate.between(datetime(2012, 1, 1), datetime(2013, 12, 31, 23, 59, 59)),)

        
    #run
    results = session.execute(stmt).all()

    for row in results:
        print(row)


with Session(engine) as session:
    #2 query
    with Session(engine) as session:
        stmt = (
            select(
                Customer.FirstName,
                Customer.LastName,
                Customer.Email,
                func.sum(Invoice.Total).label("total"),
            )
            .join(Customer.invoices)
            .group_by(
                Customer.CustomerId,
                Customer.FirstName,
                Customer.LastName,
                Customer.Email,
            )
            .order_by(desc("total"))
            .limit(10)
        )
        results = session.execute(stmt).all()
        for row in results:
            print(row)