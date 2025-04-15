from app import app

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

#    app.run(
#        host="0.0.0.0",
#        port=5000,
#        debug=True,
#        ssl_context=("path/to/cert.pem", "path/to/key.pem")
#    )
#server times out, not sure why
