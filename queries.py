from sqlalchemy import create_engine, select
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