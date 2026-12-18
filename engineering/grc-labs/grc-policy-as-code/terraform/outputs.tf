output "bucket_name" {
  description = "Synthetic primary bucket name."
  value       = aws_s3_bucket.primary.id
}

output "log_bucket_name" {
  description = "Synthetic access-log bucket name."
  value       = aws_s3_bucket.log.id
}

output "encryption_algorithm" {
  description = "Configured server-side encryption algorithm."
  value       = "AES256"
}

output "access_log_target" {
  description = "Configured destination for primary-bucket access logs."
  value       = aws_s3_bucket_logging.primary.target_bucket
}
