import qrcode
import os

# ==============================
#       UPI QR CODE MAKER
# ==============================

print("\n" + "=" * 55)
print("              💰 UPI QR CODE MAKER 💰")
print("=" * 55)

# Take UPI ID from user
upi_id = input("\n🔹 Enter your UPI ID: ")

print("\n⏳ Generating your QR codes...\n")

# UPI Payment URLs
PhonePay_url = f'upi://pay?pa={upi_id}&pn=Recipient Name&mc=0000&tid=1234567890&tr=1234'
GooglePay_url = f'upi://pay?pa={upi_id}&pn=Recipient Name&mc=0000&tid=1234567890&tr=1234'
Paytm_url = f'upi://pay?pa={upi_id}&pn=Recipient Name&mc=0000&tid=1234567890&tr=1234'

# Generate QR codes
phonepay_qr = qrcode.make(PhonePay_url)
googlepay_qr = qrcode.make(GooglePay_url)
paytm_qr = qrcode.make(Paytm_url)

# Save QR codes
phonepay_qr.save("PhonePay_QR.png")
googlepay_qr.save("GooglePay_QR.png")
paytm_qr.save("Paytm_QR.png")

# Success message
print("=" * 55)
print("             ✅ QR CODES CREATED!")
print("=" * 55)

print("\n📱 PhonePe   → PhonePay_QR.png")
print("🟢 Google Pay → GooglePay_QR.png")
print("💙 Paytm     → Paytm_QR.png")

print("\n📂 QR codes saved successfully!")
print("👤 UPI ID:", upi_id)

print("\n" + "=" * 55)
print("          🚀 Opening QR codes...")
print("=" * 55)

# Show QR codes
phonepay_qr.show()
googlepay_qr.show()
paytm_qr.show()

print("\n✨ Done! Thank you for using UPI QR Code Maker.")