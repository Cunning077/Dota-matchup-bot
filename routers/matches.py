from fastapi import APIRouter, Response, HTTPException, Depends, Request, Body

import services.matches as matches

router = APIRouter(prefix='/matches', tags=['Matches'])

@router.post("/startMatch")
def start_match(match_details: dict = Body(...)):
    bestPicks = matches.analyse_draft(match_details)    
    return bestPicks[:3]
