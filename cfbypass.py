# -*- coding: utf-8 -*-
import requests
import json

class FLareSolver:
    def __init__(self):
        self.flaresolverr_url = 'https://web1536-zoreu-app.hf.space/v1'

    def solve_get(self, url, max_timeout=60000):
        payload = {
            "cmd": "request.get",
            "url": url,
            "maxTimeout": max_timeout
        }
        headers = {"Content-Type": "application/json"}
        response = requests.post(self.flaresolverr_url, headers=headers, json=payload)
        if response.status_code == 200:
            result = response.json()
            if result.get("solution"):
                return {
                    "html": result["solution"]["response"],
                    "cookies": result["solution"]["cookies"]
                }
            else:
                raise Exception("Falha ao resolver o desafio.")
        else:
            raise Exception(f"Erro na requisição: {response.status_code}")
        

    def solve_post(self, url, post_data, max_timeout=60000):
        payload = {
            "cmd": "request.post",
            "url": url,
            "postData": post_data,
            "maxTimeout": max_timeout
        }
        headers = {"Content-Type": "application/json"}
        response = requests.post(self.flaresolverr_url, headers=headers, json=payload)
        if response.status_code == 200:
            result = response.json()
            if result.get("solution"):
                return {
                    "html": result["solution"]["response"],
                    "cookies": result["solution"]["cookies"]
                }
            else:
                raise Exception("Falha ao resolver o desafio.")
        else:
            raise Exception(f"Erro na requisição: {response.status_code}")  

    def solve_post_json(self, url, post_data, max_timeout=60000):
        payload = {
            "cmd": "request.post",
            "url": url,
            "postData": json.dumps(post_data),
            "maxTimeout": max_timeout,
            "headers": {
                "Content-Type": "application/json"
            }            
        }
        headers = {"Content-Type": "application/json"}
        response = requests.post(self.flaresolverr_url, headers=headers, json=payload)
        if response.status_code == 200:
            result = response.json()
            if result.get("solution"):
                return {
                    "html": result["solution"]["response"],
                    "cookies": result["solution"]["cookies"]
                }
            else:
                raise Exception("Falha ao resolver o desafio.")
        else:
            raise Exception(f"Erro na requisição: {response.status_code}")                
        
