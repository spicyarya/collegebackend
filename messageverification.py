import streamlit as st
import hashlib

def generate_hash(message):
    encoded_message = message.encode("utf-8")
    hash_value = hashlib.sha256(encoded_message).hexdigest()
    return hash_value

st.set_page_config(
    page_title="Message Integrity Verification",
    layout="centered"
)

st.title("Message Integrity Verification")

st.write(
    "Verify whether a message has been modified using the "
    "SHA-256 cryptographic hash algorithm."
)

st.subheader("Enter Messages")

message1 = st.text_area(
    "Original Message",
    placeholder="Enter the original message here..."
)

message2 = st.text_area(
    "Modified Message",
    placeholder="Enter the modified message here..."
)

if st.button("Verify Message Integrity"):
    if not message1 or not message2:
        st.warning("Please enter both messages.")
    else:
        hash1 = generate_hash(message1)
        hash2 = generate_hash(message2)

        st.subheader("SHA-256 Hash Values")

        st.write("Original Message Hash:")
        st.code(hash1)

        st.write("Modified Message Hash:")
        st.code(hash2)

        st.subheader("Verification Result")

        if hash1 == hash2:
            st.success(
                "RESULT: Both messages are identical.\n\n"
                "MESSAGE INTEGRITY: VERIFIED"
            )
        else:
            st.error(
                "RESULT: Messages are different.\n\n"
                "MESSAGE INTEGRITY: MODIFICATION DETECTED"
            )

        st.subheader("Independent Verification")

        verification_hash = hashlib.sha256(
            message1.encode("utf-8")
        ).hexdigest()

        if verification_hash == hash1:
            st.success("Original message hash independently verified.")
        else:
            st.error("Hash verification failed.")

        st.subheader("Hash Function Tests")

        test_message = "Hello World"

        test_hash1 = hashlib.sha256(
            test_message.encode()
        ).hexdigest()

        test_hash2 = hashlib.sha256(
            test_message.encode()
        ).hexdigest()

        if test_hash1 == test_hash2:
            st.write("Identical messages test: PASSED")
        else:
            st.write("Identical messages test: FAILED")

        modified_test = "Hello World!"

        test_hash3 = hashlib.sha256(
            modified_test.encode()
        ).hexdigest()

        if test_hash1 != test_hash3:
            st.write("Modified messages test: PASSED")
        else:
            st.write("Modified messages test: FAILED")
