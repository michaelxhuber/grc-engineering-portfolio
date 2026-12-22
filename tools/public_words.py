"""Words that a number follows in public writing, such as Python 3 or Annex 8. Other pairs look like task IDs."""

PUBLIC_WORDS = frozenset("""
    annex appendix article articles chapter clause control controls figure level page part phase requirement
    lesson section stage step table version week release
    january february march april may june july august september october november december
    ansible chrome conftest debian docker firefox go java kubernetes linux macos node nodejs opa oscal python
    rego rhel ruby terraform tls ubuntu ssl http wcag windows
    aes art cis cve cvss cwe fips gdpr iec iso nis nist pci pr rfc rsa sha soc sp utf
    ac at au ca cm cp ia ir ma mp pe pl pm ps pt ra sa sc si sr
""".split())
