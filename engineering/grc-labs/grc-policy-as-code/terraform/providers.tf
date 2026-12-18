provider "aws" {
  region = var.region

  # This project creates a plan only. These switches keep the synthetic plan
  # independent of a real AWS account while preserving normal provider schemas.
  skip_credentials_validation = true
  skip_metadata_api_check     = true
  skip_requesting_account_id  = true

  default_tags {
    tags = {
      Project         = var.project_name
      Environment     = var.environment
      ManagedBy       = "terraform"
      ComplianceScope = "grc-policy-as-code"
    }
  }
}
