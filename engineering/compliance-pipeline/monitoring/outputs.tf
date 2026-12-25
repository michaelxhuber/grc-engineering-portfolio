output "account_id" {
  value = data.aws_caller_identity.current.account_id
}

output "region" {
  value = data.aws_region.current.region
}

output "trail_name" {
  value = aws_cloudtrail.this.name
}

output "trail_arn" {
  value = aws_cloudtrail.this.arn
}

output "log_bucket" {
  value = aws_s3_bucket.trail.id
}

output "nist_standard_arn" {
  value = aws_securityhub_standards_subscription.nist.standards_arn
}
