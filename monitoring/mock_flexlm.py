import http.server, random

class MetricsHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        vcs_used = random.randint(40, 50)
        xcelium_used = random.randint(15, 30)
        body = (
            '# HELP flexlm_feature_issued Total EDA licenses issued\n'
            '# TYPE flexlm_feature_issued gauge\n'
            'flexlm_feature_issued{app="vcs",name="VCSRuntime_Net"} 50\n'
            'flexlm_feature_issued{app="xcelium",name="Xcelium_Single_Core"} 30\n'
            '# HELP flexlm_feature_used Active EDA licenses in use\n'
            '# TYPE flexlm_feature_used gauge\n'
            f'flexlm_feature_used{{app="vcs",name="VCSRuntime_Net"}} {vcs_used}\n'
            f'flexlm_feature_used{{app="xcelium",name="Xcelium_Single_Core"}} {xcelium_used}\n'
        )
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(body.encode())

http.server.HTTPServer(("0.0.0.0", 9319), MetricsHandler).serve_forever()
