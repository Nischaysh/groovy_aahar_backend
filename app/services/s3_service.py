import boto3
from app.config import settings

s3 = boto3.client(
    "s3",
    aws_access_key_id=settings.AWS_ACCESS_KEY,
    aws_secret_access_key=settings.AWS_SECRET_KEY,
    region_name=settings.AWS_REGION
)

BUCKET = settings.AWS_BUCKET_NAME

def generate_presigned_url(file_path):
    return s3.generate_presigned_url(
        "get_object",
        Params={
            "Bucket": BUCKET,
            "Key": file_path,
        },
        ExpiresIn=3600  # 1 hour
    )

async def upload_file(file, file_path):
    s3.upload_fileobj(
        file,
        BUCKET,
        file_path,
    )
    return f"https://{BUCKET}.s3.{settings.AWS_REGION}.amazonaws.com/{file_path}"

def delete_file(file_path):
    s3.delete_object(Bucket=BUCKET, Key=file_path)