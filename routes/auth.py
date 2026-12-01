import hmac

from fastapi import APIRouter, Request, Form, Depends, HTTPException
from fastapi.responses import JSONResponse
from config import ADMIN_USER, ADMIN_PASS
from middleware import limiter

router = APIRouter()


# -----------------------
# Verify Admin Dependency
# -----------------------
def verify_admin(request: Request):
    admin = request.session.get("admin")

    if not admin:
        raise HTTPException(status_code=401, detail="Unauthorized")

    return admin


# -----------------------
# Login
# -----------------------
# requests arrive through the frontend proxy, so one shared counter caps guessing for everyone
@router.post("/api/login")
@limiter.limit("5/minute;30/hour", key_func=lambda request: "admin-login")
async def login(
    request: Request,
    username: str = Form(...),
    password: str = Form(...)
):

    ok_user = hmac.compare_digest(username.encode(), (ADMIN_USER or "").encode())
    ok_pass = hmac.compare_digest(password.encode(), (ADMIN_PASS or "").encode())
    if ADMIN_PASS and ok_user and ok_pass:
        request.session["admin"] = username
        return {"success": True}

    return JSONResponse(
        status_code=401,
        content={"success": False, "message": "ชื่อผู้ใช้หรือรหัสผ่านไม่ถูกต้อง"}
    )


# -----------------------
# Logout
# -----------------------
@router.post("/api/logout")
async def logout(request: Request):

    request.session.clear()

    return {"success": True}