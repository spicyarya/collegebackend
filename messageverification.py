import streamlit as st
import hashlib

st.set_page_config(
    page_title="Message Integrity Verification",
    layout="wide"
)

def generate_hash(message):
    return hashlib.sha256(message.encode("utf-8")).hexdigest()

st.markdown("""
<style>
.block-container {
    max-width: 1100px;
    padding-top: 2rem;
}

.main-title {
    font-size: 42px;
    font-weight: 700;
    margin-bottom: 5px;
}

.subtitle {
    font-size: 17px;
    opacity: 0.7;
    margin-bottom: 30px;
}

.status-success {
    padding: 20px;
    border: 1px solid #28a745;
    border-radius: 10px;
    margin-top: 15px;
}

.status-error {
    padding: 20px;
    border: 1px solid #dc3545;
    border-radius: 10px;
    margin-top: 15px;
}

.hash-box {
    padding: 15px;
    border: 1px solid #444;
    border-radius: 8px;
    font-family: monospace;
    word-break: break-all;
}

div.stButton > button {
    width: 100%;
    height: 45px;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

if "original" not in st.session_state:
    st.session_state.original = ""

if "modified" not in st.session_state:
    st.session_state.modified = ""

st.markdown(
    '<div class="main-title">Message Integrity Verification</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">SHA-256 based message modification detection system</div>',
    unsafe_allow_html=True
)

tab1, tab2 = st.tabs(["Message Verification", "How It Works"])

with tab1:

    st.subheader("Enter Messages")

    col1, col2 = st.columns(2)

    with col1:
        message1 = st.text_area(
            "Original Message",
            value=st.session_state.original,
            height=170,
            placeholder="Enter the original message..."
        )

        st.caption(
            f"Characters: {len(message1)} | Bytes: {len(message1.encode('utf-8'))}"
        )

    with col2:
        message2 = st.text_area(
            "Modified Message",
            value=st.session_state.modified,
            height=170,
            placeholder="Enter the modified message..."
        )

        st.caption(
            f"Characters: {len(message2)} | Bytes: {len(message2.encode('utf-8'))}"
        )

    button1, button2, button3 = st.columns(3)

    with button1:
        verify = st.button("Verify Integrity", type="primary")

    with button2:
        if st.button("Load Example"):
            st.session_state.original = "Transfer Rs. 5000 to Account A"
            st.session_state.modified = "Transfer Rs. 9000 to Account A"
            st.rerun()

    with button3:
        if st.button("Reset"):
            st.session_state.original = ""
            st.session_state.modified = ""
            st.rerun()

    if verify:

        if not message1 or not message2:
            st.warning("Please enter both messages.")

        else:

            hash1 = generate_hash(message1)
            hash2 = generate_hash(message2)

            st.divider()

            st.subheader("SHA-256 Analysis")

            h1, h2 = st.columns(2)

            with h1:
                st.markdown("#### Original Message Hash")
                st.markdown(
                    f'<div class="hash-box">{hash1}</div>',
                    unsafe_allow_html=True
                )

            with h2:
                st.markdown("#### Modified Message Hash")
                st.markdown(
                    f'<div class="hash-box">{hash2}</div>',
                    unsafe_allow_html=True
                )

            matching = sum(
                a == b for a, b in zip(hash1, hash2)
            )

            percentage = (matching / len(hash1)) * 100

            st.markdown("#### Hash Comparison")

            st.progress(percentage / 100)

            m1, m2, m3 = st.columns(3)

            with m1:
                st.metric("Hash Length", "256 bits")

            with m2:
                st.metric(
                    "Matching Hex Characters",
                    f"{matching}/64"
                )

            with m3:
                st.metric(
                    "Hash Similarity",
                    f"{percentage:.1f}%"
                )

            st.markdown("### Verification Result")

            if hash1 == hash2:

                st.markdown(
                    """
                    <div class="status-success">
                    <h3>INTEGRITY VERIFIED</h3>
                    The SHA-256 hashes are identical.
                    No modification was detected.
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            else:

                st.markdown(
                    """
                    <div class="status-error">
                    <h3>MODIFICATION DETECTED</h3>
                    The SHA-256 hashes are different.
                    The message has been changed.
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            st.divider()

            st.subheader("Independent Verification")

            verification_hash = hashlib.sha256(
                message1.encode("utf-8")
            ).hexdigest()

            if verification_hash == hash1:
                st.success(
                    "Independent SHA-256 verification completed successfully."
                )
            else:
                st.error("Independent verification failed.")

            with st.expander("View Technical Details"):

                st.write("Algorithm: SHA-256")
                st.write("Digest Size: 256 bits")
                st.write("Hexadecimal Output: 64 characters")
                st.write("Encoding: UTF-8")

                st.code(
                    f"""Original Message:
{message1}

Original Hash:
{hash1}

Modified Message:
{message2}

Modified Hash:
{hash2}"""
                )

with tab2:

    st.header("How Message Integrity Verification Works")

    st.markdown("""
### 1. Message Input

The user provides an original message and another message that needs to be verified.

### 2. SHA-256 Hash Generation

Both messages are converted into SHA-256 hashes.

A SHA-256 hash always produces a **256-bit output**, represented using **64 hexadecimal characters**.

### 3. Hash Comparison

The application compares the two generated hashes.

If:

`Hash 1 = Hash 2`

the messages are identical.

If:

`Hash 1 != Hash 2`

the message has been modified.

### 4. Avalanche Effect

SHA-256 has an important cryptographic property known as the **avalanche effect**.

Even a very small change in the input can produce a dramatically different hash.

For example:

`Hello World`

and

`Hello World!`

produce completely different SHA-256 hashes.

### 5. Integrity Result

The system reports either:

**INTEGRITY VERIFIED**

or

**MODIFICATION DETECTED**
""")
