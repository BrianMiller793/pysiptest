# vim: ts=4 sw=4 et ai
import sipphone
import headerfield as hf

body='''v=0
o=FreeSWITCH 1762443502 1762443503 IN IP4 192.168.1.115
s=FreeSWITCH
c=IN IP4 192.168.1.115
t=0 0
m=audio 20898 RTP/AVP 0 9 102 103 101 104
a=rtpmap:0 PCMU/8000
a=rtpmap:9 G722/8000
a=rtpmap:102 SILK/8000
a=fmtp:102 useinbandfec=1; usedtx=0
a=rtpmap:103 opus/48000/2
a=fmtp:103 useinbandfec=1; maxaveragebitrate=30000; maxplaybackrate=48000; ptime=20; minptime=10; maxptime=40
a=rtpmap:101 telephone-event/8000
a=fmtp:101 0-15
a=rtpmap:104 telephone-event/48000
a=fmtp:104 0-15
a=rtcp-mux
a=rtcp:20898 IN IP4 192.168.1.115
a=ptime:20'''


sock_ip = hf.sdp_fields(body, 'c')[0][2:].split()[-1]
sock_addr = int(hf.sdp_fields(body, 'm')[0][2:].split()[1])

print(f'sock_ip={sock_ip}, sock_addr={sock_addr}')
