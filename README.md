# Seattle 911 Crime Incident Analysis Project

## Description

This repository contains a comprehensive real-time data processing pipeline for analyzing crime incidents in Seattle. The project ingests, processes, and analyzes both historical and real-time crime data from the Seattle government's data portal, providing insights through AWS services and data visualization tools.

**Data Source:** [Seattle Government Data Portal](https://data.seattle.gov/)

## 📈 Architecture Diagram

![Architecture Diagram](seattle_911_final.drawio.png)

## 📊 Dashboard Preview

![Seattle Crime Dashboard](Data%20Visual%20Seattle%20Crime.png)

## 🏗️ Architecture Overview

The project implements a real-time streaming architecture using AWS services and Apache Kafka:

```
Seattle Data API → Kafka Producer → Kafka Cluster → Lambda Consumer → S3 → AWS Glue/Athena → Tableau
```

## 🚀 Technologies & Services

### Core Technologies
- **Python 3.x** - Data processing and API integration
- **Apache Kafka** - Real-time data streaming
- **AWS SDK (boto3)** - AWS service integration

### AWS Services
- **AWS S3** - Data storage (historical + incremental)
- **AWS EC2** - Kafka cluster hosting
- **AWS Lambda** - Serverless data processing
- **AWS Glue** - Data catalog and ETL
- **AWS Athena** - Serverless query service

### Visualization & Analysis
- **Tableau** - Interactive dashboards and analytics
- **Pandas** - Data manipulation and processing

## 📁 Project Structure

```
Seattle-Crime-Analysis/
├── README.md                           # Project documentation
├── config.py                           # Configuration file
├── Kafka_Producer.py                   # Kafka producer for real-time data
├── Kafka_Consumer_lambda.py            # Lambda function for data consumption
├── crime_data_historical_formatted.csv # Historical crime data
├── seattle_911_final.drawio.png        # Architecture diagram
├── Data Visual Seattle Crime.png       # Dashboard screenshot
└── seattle icon.png                    # Project icon
```

## ⚙️ Configuration

The project uses a centralized `config.py` file for all configuration parameters:

- **AWS Configuration** - Region, S3 bucket, Lambda settings
- **Kafka Configuration** - Server endpoints, topics, producer settings
- **API Configuration** - Seattle data API endpoints and parameters
- **Data Processing** - Column mappings and processing rules

**Important:** Update the placeholder values in `config.py` with your actual AWS and Kafka configuration.

## 🔄 Data Flow

### 1. Historical Data Processing
- CSV data exported from Seattle data repository
- Cleaned and processed using Python
- Stored in AWS S3 bucket for baseline analysis

### 2. Real-time Data Streaming
- **Kafka Producer** (`Kafka_Producer.py`)
  - Fetches real-time data from Seattle API every second
  - Processes and filters relevant crime incident fields
  - Streams data to Kafka topic `seattle_911_crime`

- **Kafka Consumer** (`Kafka_Consumer_lambda.py`)
  - AWS Lambda function triggered by Kafka messages
  - Processes incoming crime incident data
  - Stores individual incidents as JSON files in S3 `incremental_data/` folder

### 3. Data Analysis & Visualization
- Data in S3 is cataloged using AWS Glue
- Queries executed via AWS Athena
- Results visualized in Tableau dashboard

## 📊 Data Schema

The project processes the following crime incident fields:

| Field | Description | Type |
|-------|-------------|------|
| `report_number` | Unique incident identifier | String |
| `offense_id` | Offense type identifier | String |
| `offense_start_datetime` | When offense began | DateTime |
| `offense_end_datetime` | When offense ended | DateTime |
| `report_datetime` | When incident was reported | DateTime |
| `crime_against_category` | Crime category | String |
| `offense_parent_group` | Offense group classification | String |
| `offense` | Specific offense description | String |
| `offense_code` | Offense code | String |
| `precinct` | Police precinct | String |
| `sector` | Geographic sector | String |
| `mcpp` | Micro Community Policing Plan area | String |
| `block_address` | Approximate location (100-block) | String |
| `longitude` | Geographic longitude | Float |
| `latitude` | Geographic latitude | Float |

## 🎯 Key Features

- **Real-time Processing** - Continuous ingestion of live crime data
- **Scalable Architecture** - AWS serverless services for cost-effective scaling
- **Data Quality** - Automated data validation and cleaning
- **Historical Analysis** - Baseline data for trend analysis
- **Interactive Dashboards** - Tableau visualizations for stakeholders

## 🚀 Getting Started

### Prerequisites
- AWS Account with appropriate permissions
- Python 3.7+
- Apache Kafka cluster (can be hosted on EC2)
- Tableau Desktop/Online access

### Installation
1. Clone this repository
2. Install Python dependencies:
   ```bash
   pip install pandas kafka-python boto3 requests
   ```
3. Update `config.py` with your AWS and Kafka credentials
4. Deploy the Lambda function to AWS
5. Start the Kafka producer on your EC2 instance

### Dependencies
```
pandas>=1.3.0
kafka-python>=2.0.0
boto3>=1.26.0
requests>=2.28.0
```

## 🔗 Live Dashboard

**Tableau Public Dashboard:** [Seattle Crime Analysis Dashboard](https://public.tableau.com/app/profile/samvit.patankar/viz/SeattleCrimeDashboard_17105458776540/Dashboard1)

## 🤝 Contributing

This project serves as a reference implementation for real-time crime data analysis. Feel free to:

- Fork and adapt for other cities/regions
- Enhance data processing logic
- Add new visualization components
- Improve error handling and monitoring

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 📞 Support

For questions or issues related to this implementation, please refer to the AWS documentation and Apache Kafka guides. The Seattle data API documentation is available at [data.seattle.gov](https://data.seattle.gov/).

---

**Note:** This project demonstrates a production-ready architecture for real-time crime data analysis. Ensure proper security measures and compliance with data privacy regulations when deploying in production environments.
