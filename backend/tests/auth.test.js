const request = require("supertest");
const app = require("../app");

describe("Auth API", () => {
  it("registers user", async () => {
    const res = await request(app)
      .post("/auth/register")
      .send({ username: "testuser", password: "123456" });

    expect(res.statusCode).toBe(201);
  });

  it("logs in user", async () => {
    const res = await request(app)
      .post("/auth/login")
      .send({ username: "testuser", password: "123456" });

    expect(res.body.token).toBeDefined();
  });
});
