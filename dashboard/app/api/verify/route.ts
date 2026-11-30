export async function POST(request: Request) {
  const body = await request.text();
  const response = await fetch("http://127.0.0.1:8000/verify", {
    method: "POST",
    headers: { "content-type": "application/json" },
    body,
  });
  const data = await response.text();
  return new Response(data, {
    status: response.status,
    headers: { "content-type": "application/json" },
  });
}
