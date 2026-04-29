import json
import httpx
from abc import ABC, abstractmethod
from typing import Dict, Any, Optional, List
from app.config import settings


class BaseLLMClient(ABC):
    """大模型客户端基类"""

    @abstractmethod
    def generate(self, prompt: str, system_prompt: Optional[str] = None) -> str:
        """生成文本"""
        pass

    @abstractmethod
    def generate_json(self, prompt: str, system_prompt: Optional[str] = None) -> Dict[str, Any]:
        """生成 JSON 格式响应"""
        pass


class OpenAIClient(BaseLLMClient):
    """OpenAI 客户端"""

    def __init__(self):
        self.api_key = settings.OPENAI_API_KEY
        self.api_base = settings.OPENAI_API_BASE.rstrip('/')
        self.model = settings.OPENAI_MODEL
        self.temperature = settings.LLM_TEMPERATURE
        self.max_tokens = settings.LLM_MAX_TOKENS

        if not self.api_key:
            raise ValueError("OPENAI_API_KEY 未配置")

    def generate(self, prompt: str, system_prompt: Optional[str] = None) -> str:
        messages: List[Dict[str, str]] = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})

        response = self._call_api(messages)
        return response

    def generate_json(self, prompt: str, system_prompt: Optional[str] = None) -> Dict[str, Any]:
        json_system_prompt = (
            "你是一个专业的旅行规划助手。请严格按照 JSON 格式返回结果，"
            "不要添加任何额外的解释或说明。输出必须是一个有效的 JSON 对象。"
        )
        if system_prompt:
            json_system_prompt = system_prompt + "\n\n" + json_system_prompt

        messages: List[Dict[str, str]] = [
            {"role": "system", "content": json_system_prompt},
            {"role": "user", "content": prompt + "\n\n请直接输出 JSON 结果，不要包含任何其他内容。"}
        ]

        response = self._call_api(messages)
        return self._parse_json_response(response)

    def _call_api(self, messages: List[Dict[str, str]]) -> str:
        url = f"{self.api_base}/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        data = {
            "model": self.model,
            "messages": messages,
            "temperature": self.temperature,
            "max_tokens": self.max_tokens,
        }

        with httpx.Client(timeout=120) as client:
            response = client.post(url, headers=headers, json=data)
            response.raise_for_status()
            result = response.json()
            return result["choices"][0]["message"]["content"]

    def _parse_json_response(self, response: str) -> Dict[str, Any]:
        cleaned = response.strip()
        if cleaned.startswith('```json'):
            cleaned = cleaned[7:]
        if cleaned.startswith('```'):
            cleaned = cleaned[3:]
        if cleaned.endswith('```'):
            cleaned = cleaned[:-3]

        cleaned = cleaned.strip()

        try:
            return json.loads(cleaned)
        except json.JSONDecodeError as e:
            raise ValueError(f"无法解析 JSON 响应: {e}\n原始响应: {response}")


class QwenClient(BaseLLMClient):
    """阿里灵积 - 通义千问客户端"""

    def __init__(self):
        self.api_key = settings.QWEN_API_KEY
        self.model = settings.QWEN_MODEL
        self.temperature = settings.LLM_TEMPERATURE
        self.max_tokens = settings.LLM_MAX_TOKENS

        if not self.api_key:
            raise ValueError("QWEN_API_KEY 未配置")

    def generate(self, prompt: str, system_prompt: Optional[str] = None) -> str:
        messages: List[Dict[str, str]] = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})

        response = self._call_api(messages)
        return response

    def generate_json(self, prompt: str, system_prompt: Optional[str] = None) -> Dict[str, Any]:
        json_system_prompt = (
            "你是一个专业的旅行规划助手。请严格按照 JSON 格式返回结果，"
            "不要添加任何额外的解释或说明。输出必须是一个有效的 JSON 对象。"
        )
        if system_prompt:
            json_system_prompt = system_prompt + "\n\n" + json_system_prompt

        messages: List[Dict[str, str]] = [
            {"role": "system", "content": json_system_prompt},
            {"role": "user", "content": prompt + "\n\n请直接输出 JSON 结果，不要包含任何其他内容。"}
        ]

        response = self._call_api(messages)
        return self._parse_json_response(response)

    def _call_api(self, messages: List[Dict[str, str]]) -> str:
        url = "https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        data = {
            "model": self.model,
            "input": {
                "messages": messages
            },
            "parameters": {
                "temperature": self.temperature,
                "max_tokens": self.max_tokens,
                "result_format": "message"
            }
        }

        with httpx.Client(timeout=120) as client:
            response = client.post(url, headers=headers, json=data)
            response.raise_for_status()
            result = response.json()
            return result["output"]["choices"][0]["message"]["content"]

    def _parse_json_response(self, response: str) -> Dict[str, Any]:
        cleaned = response.strip()
        if cleaned.startswith('```json'):
            cleaned = cleaned[7:]
        if cleaned.startswith('```'):
            cleaned = cleaned[3:]
        if cleaned.endswith('```'):
            cleaned = cleaned[:-3]

        cleaned = cleaned.strip()

        try:
            return json.loads(cleaned)
        except json.JSONDecodeError as e:
            raise ValueError(f"无法解析 JSON 响应: {e}\n原始响应: {response}")


class WenxinClient(BaseLLMClient):
    """百度文心一言客户端"""

    def __init__(self):
        self.api_key = settings.WENXIN_API_KEY
        self.secret_key = settings.WENXIN_SECRET_KEY
        self.model = settings.WENXIN_MODEL
        self.temperature = settings.LLM_TEMPERATURE
        self.max_tokens = settings.LLM_MAX_TOKENS
        self._access_token: Optional[str] = None

        if not self.api_key or not self.secret_key:
            raise ValueError("WENXIN_API_KEY 或 WENXIN_SECRET_KEY 未配置")

    def _get_access_token(self) -> str:
        if self._access_token:
            return self._access_token

        url = (
            f"https://aip.baidubce.com/oauth/2.0/token"
            f"?grant_type=client_credentials"
            f"&client_id={self.api_key}"
            f"&client_secret={self.secret_key}"
        )

        with httpx.Client(timeout=30) as client:
            response = client.post(url)
            response.raise_for_status()
            result = response.json()
            self._access_token = result["access_token"]
            return self._access_token

    def generate(self, prompt: str, system_prompt: Optional[str] = None) -> str:
        messages: List[Dict[str, str]] = []
        if system_prompt:
            messages.append({"role": "user", "content": system_prompt})
            messages.append({"role": "assistant", "content": "好的，我理解了。"})
        messages.append({"role": "user", "content": prompt})

        response = self._call_api(messages)
        return response

    def generate_json(self, prompt: str, system_prompt: Optional[str] = None) -> Dict[str, Any]:
        json_system_prompt = (
            "你是一个专业的旅行规划助手。请严格按照 JSON 格式返回结果，"
            "不要添加任何额外的解释或说明。输出必须是一个有效的 JSON 对象。"
        )
        if system_prompt:
            json_system_prompt = system_prompt + "\n\n" + json_system_prompt

        messages: List[Dict[str, str]] = [
            {"role": "user", "content": json_system_prompt},
            {"role": "assistant", "content": "好的，我会严格按照 JSON 格式返回结果。"},
            {"role": "user", "content": prompt + "\n\n请直接输出 JSON 结果，不要包含任何其他内容。"}
        ]

        response = self._call_api(messages)
        return self._parse_json_response(response)

    def _call_api(self, messages: List[Dict[str, str]]) -> str:
        access_token = self._get_access_token()
        model_endpoints = {
            "ernie-3.5": "completions",
            "ernie-4.0": "completions_pro",
            "ernie-turbo": "ernie-turbo",
        }
        endpoint = model_endpoints.get(self.model, "completions")
        url = f"https://aip.baidubce.com/rpc/2.0/ai_custom/v1/wenxinworkshop/chat/{endpoint}?access_token={access_token}"

        headers = {"Content-Type": "application/json"}
        data = {
            "messages": messages,
            "temperature": self.temperature,
            "max_output_tokens": self.max_tokens,
        }

        with httpx.Client(timeout=120) as client:
            response = client.post(url, headers=headers, json=data)
            response.raise_for_status()
            result = response.json()
            return result["result"]

    def _parse_json_response(self, response: str) -> Dict[str, Any]:
        cleaned = response.strip()
        if cleaned.startswith('```json'):
            cleaned = cleaned[7:]
        if cleaned.startswith('```'):
            cleaned = cleaned[3:]
        if cleaned.endswith('```'):
            cleaned = cleaned[:-3]

        cleaned = cleaned.strip()

        try:
            return json.loads(cleaned)
        except json.JSONDecodeError as e:
            raise ValueError(f"无法解析 JSON 响应: {e}\n原始响应: {response}")


class DoubaoClient(BaseLLMClient):
    """字节豆包客户端（OpenAI 兼容接口）"""

    def __init__(self):
        self.api_key = settings.DOUBAO_API_KEY
        self.model = settings.DOUBAO_MODEL
        self.api_base = "https://ark.cn-beijing.volces.com/api/v3"
        self.temperature = settings.LLM_TEMPERATURE
        self.max_tokens = settings.LLM_MAX_TOKENS

        if not self.api_key:
            raise ValueError("DOUBAO_API_KEY 未配置")

    def generate(self, prompt: str, system_prompt: Optional[str] = None) -> str:
        messages: List[Dict[str, str]] = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})

        response = self._call_api(messages)
        return response

    def generate_json(self, prompt: str, system_prompt: Optional[str] = None) -> Dict[str, Any]:
        json_system_prompt = (
            "你是一个专业的旅行规划助手。请严格按照 JSON 格式返回结果，"
            "不要添加任何额外的解释或说明。输出必须是一个有效的 JSON 对象。"
        )
        if system_prompt:
            json_system_prompt = system_prompt + "\n\n" + json_system_prompt

        messages: List[Dict[str, str]] = [
            {"role": "system", "content": json_system_prompt},
            {"role": "user", "content": prompt + "\n\n请直接输出 JSON 结果，不要包含任何其他内容。"}
        ]

        response = self._call_api(messages)
        return self._parse_json_response(response)

    def _call_api(self, messages: List[Dict[str, str]]) -> str:
        url = f"{self.api_base}/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        data = {
            "model": self.model,
            "messages": messages,
            "temperature": self.temperature,
            "max_tokens": self.max_tokens,
        }

        with httpx.Client(timeout=120) as client:
            response = client.post(url, headers=headers, json=data)
            response.raise_for_status()
            result = response.json()
            return result["choices"][0]["message"]["content"]

    def _parse_json_response(self, response: str) -> Dict[str, Any]:
        cleaned = response.strip()
        if cleaned.startswith('```json'):
            cleaned = cleaned[7:]
        if cleaned.startswith('```'):
            cleaned = cleaned[3:]
        if cleaned.endswith('```'):
            cleaned = cleaned[:-3]

        cleaned = cleaned.strip()

        try:
            return json.loads(cleaned)
        except json.JSONDecodeError as e:
            raise ValueError(f"无法解析 JSON 响应: {e}\n原始响应: {response}")


class MockLLMClient(BaseLLMClient):
    """模拟大模型客户端（使用本地数据，无需 API Key）"""

    def __init__(self):
        self.temperature = settings.LLM_TEMPERATURE
        self.max_tokens = settings.LLM_MAX_TOKENS

    def generate(self, prompt: str, system_prompt: Optional[str] = None) -> str:
        return "这是模拟的文本生成响应。"

    def generate_json(self, prompt: str, system_prompt: Optional[str] = None) -> Dict[str, Any]:
        return {
            "message": "使用模拟模式，请配置真实的大模型 API Key 以获取智能规划结果。",
            "note": "当前使用本地数据模拟，请在 .env 中配置 LLM_PROVIDER 和 API Key"
        }


def get_llm_client() -> BaseLLMClient:
    """根据配置获取对应的大模型客户端"""
    provider = settings.LLM_PROVIDER

    if provider == "openai" or provider == "openai-compatible":
        return OpenAIClient()
    elif provider == "qwen":
        return QwenClient()
    elif provider == "wenxin":
        return WenxinClient()
    elif provider == "doubao":
        return DoubaoClient()
    elif provider == "mock":
        return MockLLMClient()
    else:
        raise ValueError(f"不支持的 LLM 提供商: {provider}")
