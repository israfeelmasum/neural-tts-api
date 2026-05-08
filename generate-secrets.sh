#!/bin/bash
# Generate a secure .env file for Edge TTS API

if command -v openssl &>/dev/null; then
  SECRET=$(openssl rand -base64 32 | tr -d '/+=' | head -c 43)
else
  SECRET=$(python3 -c "import secrets; print(secrets.token_urlsafe(32))")
fi

cat > .env <<EOF
API_SECRET=${SECRET}
PORT=8000
HOST=0.0.0.0
EOF

echo ""
echo "✅ .env created successfully!"
echo ""
echo "Your API Secret Key:"
echo "  ${SECRET}"
echo ""
echo "Usage:"
echo "  curl -H \"X-API-Key: ${SECRET}\" http://localhost:8000/voices"
echo ""
