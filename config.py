# Configuration file for Seattle Crime Analysis Project

# AWS Configuration
AWS_REGION = 'us-west-2'  # Seattle is in US West region
S3_BUCKET_NAME = '<bucket_name>'  # Replace with your actual S3 bucket name
S3_FOLDER_NAME = 'incremental_data'

# Kafka Configuration
KAFKA_BOOTSTRAP_SERVERS = ['<domain>:9092']  # Replace with your Kafka server domain/IP
KAFKA_TOPIC = 'seattle_911_crime'
KAFKA_PRODUCER_CONFIG = {
    'bootstrap_servers': KAFKA_BOOTSTRAP_SERVERS,
    'value_serializer': lambda x: x.encode('utf-8')
}

# Seattle Data API Configuration
SEATTLE_API_BASE_URL = 'https://data.seattle.gov/resource/tazs-3rd5.json'
API_LIMIT = 200
API_OFFSET = 0

# Data Processing Configuration
DATETIME_COLUMNS = ['offense_start_datetime', 'offense_end_datetime', 'report_datetime']
SELECTED_COLUMNS = [
    'report_number', 'offense_id', 'offense_start_datetime',
    'offense_end_datetime', 'report_datetime', 
    'crime_against_category', 'offense_parent_group', 'offense',
    'offense_code', 'precinct', 'sector', 'mcpp',
    '_100_block_address', 'longitude', 'latitude'
]

# Lambda Configuration
LAMBDA_TIMEOUT = 300  # 5 minutes
LAMBDA_MEMORY = 512   # 512 MB

# Data Refresh Configuration
DATA_REFRESH_INTERVAL = 1  # seconds between data fetches
HISTORICAL_DATA_DAYS = 1   # days of historical data to fetch 