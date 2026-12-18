# METADATA
# title: SC-28 - Encryption at Rest (AWS S3)
# description: Every aws_s3_bucket must have a matching server-side encryption configuration.
# custom:
#   control_id: SC-28
#   framework: nist-800-53
#   severity: high
#   remediation: Add aws_s3_bucket_server_side_encryption_configuration referencing the bucket.
package compliance.sc28_aws

import rego.v1

s3_buckets := [r |
	some r in input.configuration.root_module.resources
	r.type == "aws_s3_bucket"
]

encryption_refs contains ref if {
	some r in input.configuration.root_module.resources
	r.type == "aws_s3_bucket_server_side_encryption_configuration"
	some ref in r.expressions.bucket.references
}

bucket_addr(name) := sprintf("aws_s3_bucket.%s", [name])

encrypted(name) if encryption_refs[bucket_addr(name)]

encrypted(name) if encryption_refs[sprintf("%s.id", [bucket_addr(name)])]

deny contains msg if {
	some b in s3_buckets
	not encrypted(b.name)
	addr := bucket_addr(b.name)
	msg := sprintf("SC-28: %s has no matching aws_s3_bucket_server_side_encryption_configuration. Add one that references this bucket.", [addr])
}
