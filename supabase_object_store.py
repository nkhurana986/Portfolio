from supabase import create_client, Client

SUPABASE_URL = "https://fkmvxvouhvyjhqfyevwn.supabase.co" # Replace with your Supabase URL
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImZrbXZ4dm91aHZ5amhxZnlldnduIiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImlhdCI6MTc2OTA3MjA4MCwiZXhwIjoyMDg0NjQ4MDgwfQ.KS7UI6mH69tGhmEIDEkTRWaLtfIKoG6SoaEujqOD7Hs" # Replace with your Supabase API key

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

bucket_name = "image1" # Name of the bucket to be created
image_path = "/Users/namankhurana/Downloads/CC-Lab1/PES1UG23CS376.jpeg"  # Replace with the local image path
image_name = "PES1UG23CS376.jpeg"  # Desired name for the uploaded file

# Step 1: Create a storage bucket
# try:
#     response = supabase.storage.create_bucket(bucket_name,   
#     options={
#         "public": True, # Make the bucket public
#         "allowed_mime_types": ["image/png"], # Allow only PNG images
#         "file_size_limit": 1024*1024, # Limit file size to 1MB
#     }
#     )
#     print(f"Bucket '{bucket_name}' created successfully.")
# except Exception as e:
#     print(f"Bucket creation error: {e}")

# # # Step 2: Upload an image to the bucket

# try:
#     with open(image_path, 'rb') as f:
#         response = supabase.storage.from_(bucket_name).upload(
#             file=f, # File object
#             path=image_name,  # Name of the file in the bucket
#             file_options={"content-type":"image/png","cache-control": "3600", "upsert": "False"}, 
#         )
#         print(f"Image uploaded successfully: {response}")
# except Exception as e:
#     print(f"Image upload error: {e}")


# # Step 3: Get the public URL of the image

try:
    public_url =  supabase.storage.from_(bucket_name).get_public_url(
  image_path
)
    print(f"Public URL of the image: {public_url}")
except Exception as e:
    print(f"Error getting public URL: {e}")

