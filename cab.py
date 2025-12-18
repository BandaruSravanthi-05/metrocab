import streamlit as st
import qrcode
from io import BytesIO
import uuid
from PIL import Image

# ---------------- QR GENERATION FUNCTION ----------------
def generate_qr(data):
    qr = qrcode.QRCode(version=1, box_size=10, border=4)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    return img

# ---------------- STREAMLIT UI ----------------
st.set_page_config(page_title="Metro & Cab Booking System")
st.title("🚇 Metro Ticket Booking System")

stations = ["Ameerpet", "Miyapur", "LB Nagar", "KPHP", "JNTU"]

# ---------------- METRO BOOKING ----------------
st.header("Metro Ticket Booking")

name = st.text_input("Passenger Name")
source = st.selectbox("Source Station", stations)
destination = st.selectbox("Destination Station", stations)
no_of_ticket = st.number_input("Number of Tickets", min_value=1, value=1)

price_per_ticket = 30
metro_amount = no_of_ticket * price_per_ticket
st.info(f"Metro Fare : ₹{metro_amount}")

# ---------------- CAB OPTION ----------------
st.header("Cab Option")
want_cab = st.radio("Do you want a cab?", ["No", "Yes"])

cab_fare = 0
pickup = drop = cab_type = ""

if want_cab == "Yes":
    st.subheader("Cab Booking Details")

    pickup = st.selectbox("Pickup Location", stations)
    drop = st.selectbox("Drop Location", stations)

    cab_type = st.selectbox("Cab Type", ["Mini", "Sedan", "SUV"])
    cab_price = {"Mini": 80, "Sedan": 120, "SUV": 180}
    cab_fare = cab_price[cab_type]

    st.info(f"Cab Fare : ₹{cab_fare}")

# ---------------- BOOKING BUTTON ----------------
if st.button("Book Ticket"):
    if name.strip() == "":
        st.error("Please enter passenger name")
    elif source == destination:
        st.error("Metro source and destination cannot be same")
    elif want_cab == "Yes" and pickup == drop:
        st.error("Cab pickup and drop cannot be same")
    else:
        booking_id = str(uuid.uuid4())[:8]
        total_amount = metro_amount + cab_fare

        qr_data = (
            f"Booking ID : {booking_id}\n"
            f"Passenger : {name}\n"
            f"Metro : {source} → {destination}\n"
            f"Tickets : {no_of_ticket}\n"
            f"Metro Fare : ₹{metro_amount}\n"
        )

        if want_cab == "Yes":
            qr_data += (
                f"Cab : {pickup} → {drop}\n"
                f"Cab Type : {cab_type}\n"
                f"Cab Fare : ₹{cab_fare}\n"
            )

        qr_data += f"Total Amount : ₹{total_amount}"

        qr_img = generate_qr(qr_data)
        buf = BytesIO()
        qr_img.save(buf, format="PNG")

        st.success("🎉 Booking Successful")

        st.subheader("Booking Summary")
        st.write(f"🆔 Booking ID : {booking_id}")
        st.write(f"👤 Passenger : {name}")
        st.write(f"🚇 Metro : {source} → {destination}")
        st.write(f"🎫 Tickets : {no_of_ticket}")
        st.write(f"💰 Metro Fare : ₹{metro_amount}")

        if want_cab == "Yes":
            st.write("---")
            st.write(f"🚕 Cab : {pickup} → {drop}")
            st.write(f"🚗 Cab Type : {cab_type}")
            st.write(f"💰 Cab Fare : ₹{cab_fare}")

        st.success(f"Total Amount Paid : ₹{total_amount}")
        st.image(buf.getvalue(), width=250)
