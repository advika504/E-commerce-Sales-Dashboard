import streamlit as st
import pandas as pd
import plotly.express as px

####################################################################################################################

#CONFIGURE THE PAGE
st.set_page_config(
    page_title = "E-Commerce Sales Dashboard",
    page_icon = "📊",
    layout ="wide"
)

#page title
st.title("E- Commerce Sales Dashboard 📊") #Main Heading
st.divider() #creates a line after the heading

df = pd.read_csv("data/processed/sales_cleaned.csv") #reads the csv file and stores in df
df["Order Date"] = pd.to_datetime(df["Order Date"])

###################################################################################################################

#Sidebar Filters
st.sidebar.header("📂Filters") #sidebar uses the left panel and header gives the heading

category = st.sidebar.multiselect( #creates a dropdown menu
    "Select Category",
    options = df['Category'].unique(),
    default = df['Category'].unique() #everything will be selected by default
)
#region filter
region = st.sidebar.multiselect(
    "Select Region",
    options = df['Region'].unique(),
    default  = df['Region'].unique()
)

#Apply the categor filter
filtered_df = df[df['Category'].isin(category)] #.isin(category) checks wether the 
# Category of a row is from the selected category or not and return true/false based on that.

# Apply Region Filter
filtered_df = filtered_df[filtered_df['Region'].isin(region)] #applies the region filter on the filtered dataframe

####################################################################################################################

# KPI DASHBOARD METRICS
#Calculate metrics
total_sales = filtered_df['Sales'].sum()
total_profit = filtered_df['Profit'].sum()
total_orders = filtered_df['Order ID'].nunique() #we used nunique since there can be more than one row with same id
total_quantity = filtered_df['Quantity'].sum()

#create columns on the top
col1,col2,col3,col4 = st.columns(4)

with col1:        #metric function is used to show the metrics on the dashboard
    st.metric("Total Sales", f"${total_sales:,.2f}") #f is used to format the number with commas and 2 decimal places
with col2:        #metric function is used to show the metrics on the dashboard
    st.metric("Total Profit", f"${total_profit:,.2f}")
with col3:        #metric function is used to show the metrics on the dashboard
    st.metric("Total Orders", f"{total_orders:,d}") #d is used to format the number with commas and no decimal places
with col4:        #metric function is used to show the metrics on the dashboard
    st.metric("Total Quantity", f"{total_quantity:,d}")   

st.divider() #creates a line after the heading

####################################################################################################################

category_sales = (
    filtered_df
    .groupby("Category")["Sales"].sum()
    .reset_index() #reset_index() is used to make the dataframe structure of this
)

fig1 = px.pie(
    category_sales,
    names = "Category",
    values = "Sales",
    title = "Sales by Category",
    hole = 0.45
)

regional_sales = (
    filtered_df
    .groupby("Region")["Sales"].sum()
    .reset_index() #reset_index() is used to make the dataframe structure of this
)

fig2 = px.bar(
    regional_sales,
    x = "Region",
    y = "Sales",
    title = "Sales by Region"
)

monthly_sales = (
    filtered_df
    .groupby(filtered_df["Order Date"].dt.to_period("M"))["Sales"].sum()
    .reset_index()
    #dt.to_period("M") is used to convert the date to month period so that we can group by month
)
#convert the month period to datetime format so that we can plot it on the x-axis
monthly_sales['Order Date'] = monthly_sales['Order Date'].dt.to_timestamp()


fig3 = px.line(
    monthly_sales,
    x= "Order Date",
    y = "Sales",
    title = "Sales Over Time",
    color_discrete_sequence = ["#FF9A47"]
)
#show the chart on the dashboard
left , centre, right = st.columns(3)  
with left:
    st.plotly_chart(fig1, use_container_width = True) #use_container_width makes the chart responsive to the screen size
with centre:
    st.plotly_chart(fig3, use_container_width = True) 
with right:
    st.plotly_chart(fig2, use_container_width = True) #use_container_width makes the chart responsive to the screen size

st.divider() #creates a line after the heading

####################################################################################################################

st.dataframe(filtered_df) #shows the rows from the filtered dataframe on the dashboard
st.divider() #creates a line after the heading













