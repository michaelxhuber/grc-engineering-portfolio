variable "region" {
  type        = string
  description = "AWS region for the log bucket, trail home, and Security Hub API calls."
  default     = "eu-central-1"
}

variable "name_prefix" {
  type        = string
  description = "Prefix for lab resource names. Keep short: S3 names are global."
  default     = "grc-w5"
}
