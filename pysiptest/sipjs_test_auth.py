# vim: ai et ts=4 sw=4

from digestauth import SipDigestAuth

sip_digest_auth = SipDigestAuth()
challenge = 'Digest realm="teo", nonce="9b62a582-62f0-4d58-896a-e23c24e06deb", algorithm=MD5, qop="auth"'
#challenge = 'Digest realm="teo", nonce="1ee59aae-e697-40b5-94d9-7cbac1b3ba9a", algorithm=MD5, qop="auth"'
#challenge = 'Digest realm="teo", nonce="8724d0df-d34f-4e01-9a76-1490278b7cde", algorithm=MD5, qop="auth"'

sip_digest_auth.cnonce = 'dihpnaauuhq5'
#sip_digest_auth.cnonce = 'ebcb82d2'
sip_digest_auth.nonce_count = 0x1

sip_digest_auth.parse_challenge(challenge)
auth_resp = sip_digest_auth.get_auth_digest("REGISTER", "sip:teo", "2010", "undefined", None)
print(auth_resp)
