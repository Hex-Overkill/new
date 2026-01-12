import cloudinary.uploader

def upload_file(file, folder, resource_type="auto"):
    """
    Upload file to Cloudinary
    Returns secure URL
    """
    result = cloudinary.uploader.upload(
        file,
        folder=folder,
        resource_type=resource_type
    )
    return result.get("secure_url")
