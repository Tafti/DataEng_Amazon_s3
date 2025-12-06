
import os
import boto3
from pathlib import Path
from dotenv import load_dotenv

def upload_data_to_s3():
    """Upload data from data/raw/ to S3 bucket"""
    
    print("Starting data upload to S3...")
    
    # Load environment variables
    load_dotenv()
    
    # Get AWS credentials from .env file
    bucket_name = os.getenv('AWS_S3_BUCKET_NAME')
    region = os.getenv('AWS_DEFAULT_REGION', 'us-east-1')
    
    if not bucket_name:
        print("ERROR: AWS_S3_BUCKET_NAME not found in .env file!")
        return False
    
    print(f"Bucket: {bucket_name}")
    print(f"Region: {region}")
    
    try:
        # Create S3 client
        s3 = boto3.client('s3', region_name=region)
        
        # Create bucket if it doesn't exist
        try:
            s3.head_bucket(Bucket=bucket_name)
            print(f"Bucket '{bucket_name}' exists")
        except:
            print(f"Creating bucket '{bucket_name}'...")
            if region == 'us-east-1':
                s3.create_bucket(Bucket=bucket_name)
            else:
                s3.create_bucket(
                    Bucket=bucket_name,
                    CreateBucketConfiguration={'LocationConstraint': region}
                )
            print(f"Bucket created!")

        
        # Find CSV files in data/raw/

        data_folder = Path(__file__).resolve().parent.parent.parent.parent / 'data' / 'raw'
        print(f"Data folder: {data_folder}")
        if not data_folder.exists():
            print(f"ERROR: Data folder '{data_folder}' does not exist!")
            return False

        # csv_files = [f.name for f in data_folder.glob('*.csv')]
        csv_files = [f for f in data_folder.glob('*.csv')]
        print(csv_files)
        
        if not csv_files:
            print(f"No CSV files found in '{data_folder}'")
            return False
        for file_name in csv_files:
            s3_key = f"raw-data/{file_name.name}"
            print(f"Uploading {file_name} to S3 bucket '{bucket_name}'...")
            try:
                s3.upload_file(str(file_name), bucket_name, s3_key)
                print(f"Uploaded {file_name} successfully!")
                
            except Exception as upload_error:
                print(f"ERROR: {upload_error}")
        return True
    except Exception as e:
        print(f"ERROR: {e}")    

        # Verification
def verify_upload():
        
        load_dotenv()
    
        print("\n\n\n\nVerifying uploaded files in S3...")
        bucket_name = os.getenv('AWS_S3_BUCKET_NAME')
        region = os.getenv('AWS_DEFAULT_REGION', 'us-east-1')
        s3 = boto3.client('s3', region_name=region)
        print("\nVerifying uploaded files in S3...")
        try:
            response = s3.list_objects_v2(Bucket=bucket_name, Prefix='raw-data/')
            if 'Contents' in response:
                print("Files in S3 bucket:")
                for obj in response['Contents']:
                    print(f" - {obj['Key']}")
            else:
                print("No files found in S3 bucket under 'raw-data/'")
        except Exception as list_error:
            print(f"ERROR: {list_error}")

        return True
     

if __name__ == "__main__":
    # Run upload
    success = upload_data_to_s3()
    
    # Verify if upload was successful
    if success:
        verify_upload()
    
    print("\nNext step: Data processing and transformation!")
