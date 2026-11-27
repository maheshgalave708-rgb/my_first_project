import streamlit as st
import pandas as pd

from banker import bankers_algorithm, calculate_need
from security import check_request
from database import (
    create_database,
    log_activity,
    get_logs,
    create_security_table,
    log_security_event,
    get_security_events
)
st.set_page_config(
    page_title="Secure Resource Simulator",
    page_icon="🔐",
    layout="wide"
)

# Initialize database
create_database()
create_security_table()

# Resource configuration
TOTAL = [8, 16]

INITIAL_ALLOCATION = [
    [1, 2],
    [1, 1],
    [2, 2]
]

MAXIMUM = [
    [3, 5],
    [2, 4],
    [4, 6]
]

# Initialize session data
if "allocation" not in st.session_state:
    st.session_state.allocation = [
        row.copy() for row in INITIAL_ALLOCATION
    ]

if "available" not in st.session_state:
    st.session_state.available = [
        TOTAL[j] - sum(
            row[j] for row in st.session_state.allocation
        )
        for j in range(2)
    ]

# Dashboard heading
st.title("🔐 Secure Resource Allocation Simulator")

st.write("Monitor, validate and allocate system resources safely.")

# Reset simulation
if st.button("Reset Simulation"):
    st.session_state.allocation = [
        row.copy() for row in INITIAL_ALLOCATION
    ]

    st.session_state.available = [
        TOTAL[j] - sum(
            row[j] for row in st.session_state.allocation
        )
        for j in range(2)
    ]

    st.rerun()

# Resource metrics
available = st.session_state.available
allocation = st.session_state.allocation

col1, col2, col3 = st.columns(3)

col1.metric("Total CPU", f"{TOTAL[0]} Cores")
col2.metric("Available RAM", f"{available[1]} GB")
col3.metric("Active Processes", "3")

st.divider()

# Process information
st.subheader("📊 Process Information")

need = calculate_need(MAXIMUM, allocation)

process_data = []

for i in range(3):
    process_data.append({
        "Process": f"P{i}",
        "CPU Allocated": allocation[i][0],
        "RAM Allocated": allocation[i][1],
        "CPU Maximum": MAXIMUM[i][0],
        "RAM Maximum": MAXIMUM[i][1],
        "CPU Need": need[i][0],
        "RAM Need": need[i][1]
    })

st.dataframe(
    pd.DataFrame(process_data),
    use_container_width=True
)

st.write("### Available Resources")

st.write(f"CPU: {available[0]} Cores")
st.write(f"RAM: {available[1]} GB")

st.divider()

# Resource allocation section
st.subheader("⚙️ Request Resource Allocation")

process = st.selectbox(
    "Select Process",
    ["P0", "P1", "P2"]
)

cpu_request = st.number_input(
    "CPU Request",
    min_value=0,
    max_value=8,
    value=1
)

ram_request = st.number_input(
    "RAM Request (GB)",
    min_value=0,
    max_value=16,
    value=1
)

if st.button("Check and Allocate Resources"):

    index = int(process[1])

    request = [cpu_request, ram_request]

    current_need = calculate_need(
        MAXIMUM, st.session_state.allocation
    )

    # Security validation
    valid, message = check_request(
        request,
        current_need[index],
        st.session_state.available
    )

    if not valid:

        log_activity(
            process,
            f"CPU:{cpu_request}, RAM:{ram_request}",
            sum(request),
            "REJECTED"
        )

        st.error(message)

    elif sum(request) == 0:

        st.warning("Please request at least one resource.")

    else:

        # Temporary allocation
        new_allocation = [
            row.copy()
            for row in st.session_state.allocation
        ]

        new_available = (
            st.session_state.available.copy()
        )

        new_allocation[index][0] += cpu_request
        new_allocation[index][1] += ram_request

        new_available[0] -= cpu_request
        new_available[1] -= ram_request

        # Check system safety
        safe, sequence = bankers_algorithm(
            new_available,
            new_allocation,
            MAXIMUM
        )

        if safe:

            # Commit allocation
            st.session_state.allocation = new_allocation
            st.session_state.available = new_available

            log_activity(
                process,
                f"CPU:{cpu_request}, RAM:{ram_request}",
                sum(request),
                "APPROVED"
            )

            st.success("Resource allocation approved!")

            st.write(
                "Safe Sequence:",
                " → ".join(
                    f"P{i}" for i in sequence
                )
            )

        else:

            log_activity(
                process,
                f"CPU:{cpu_request}, RAM:{ram_request}",
                sum(request),
                "REJECTED"
            )

            st.error(
                "Allocation rejected: System would enter an unsafe state!"
            )

st.divider()

# Activity logs
st.subheader("🔍 Security and Activity Logs")

logs = get_logs()

if logs:

    log_df = pd.DataFrame(
        logs,
        columns=[
            "ID",
            "Process",
            "Resource",
            "Quantity",
            "Status",
            "Timestamp"
        ]
    )

    st.dataframe(
        log_df,
        use_container_width=True
    )

else:

    st.info("No activity recorded yet.")
# ADVANCED RESOURCE VISUALIZATION

st.divider()

st.header("📊 Advanced Resource Monitoring")

# Calculate allocated resources
total_cpu_allocated = sum(
    row[0] for row in st.session_state.allocation
)

total_ram_allocated = sum(
    row[1] for row in st.session_state.allocation
)

# Calculate percentages
cpu_usage = (total_cpu_allocated / TOTAL[0]) * 100
ram_usage = (total_ram_allocated / TOTAL[1]) * 100

# Display metrics
col1, col2 = st.columns(2)

with col1:
    st.metric(
        "CPU Utilization",
        f"{cpu_usage:.1f}%"
    )

    st.progress(min(cpu_usage / 100, 1.0))

with col2:
    st.metric(
        "RAM Utilization",
        f"{ram_usage:.1f}%"
    )

    st.progress(min(ram_usage / 100, 1.0))

# Resource chart
st.subheader("Resource Allocation Overview")

resource_data = pd.DataFrame({
    "Allocated": [
        total_cpu_allocated,
        total_ram_allocated
    ],
    "Available": [
        st.session_state.available[0],
        st.session_state.available[1]
    ]
}, index=["CPU", "RAM"])

st.bar_chart(resource_data)

# Process chart
st.subheader("Process-wise Resource Usage")

process_chart = pd.DataFrame({
    "CPU": [
        row[0] for row in st.session_state.allocation
    ],
    "RAM": [
        row[1] for row in st.session_state.allocation
    ]
}, index=["P0", "P1", "P2"])

st.bar_chart(process_chart)

# System status
st.subheader("🛡️ System Security Status")

safe, sequence = bankers_algorithm(
    st.session_state.available,
    st.session_state.allocation,
    MAXIMUM
)

if safe:
    st.success("SYSTEM STATUS: SAFE")

    st.write(
        "Safe execution sequence:",
        " → ".join(f"P{i}" for i in sequence)
    )

else:
    st.error("SYSTEM STATUS: UNSAFE")

st.info(
    "Resource monitoring updated using current simulation data."
)

st.caption(
    "Secure Resource Allocation Simulator | Python + Streamlit"
)
st.subheader("🔐 Security Event Monitor")

security_events = get_security_events()

if security_events:
    for event in security_events:
        event_id, name, severity, details, timestamp = event

        st.write(f"Event: {name}")
        st.write(f"Severity: {severity}")
        st.write(f"Details: {details}")
        st.write(f"Time: {timestamp}")
        st.divider()
else:
    st.info("No security events recorded yet.")