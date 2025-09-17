from fastapi import Request, HTTPException, status
from backend.db.models import RoleEnum

async def require_role(request: Request, allowed_roles: list):
    user = request.state.user
    if not user or user.role not in allowed_roles:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")
