"""ベースモデルクラス。

仕様から生成されるモデルの基底クラスを定義する。
"""

from datetime import datetime

from pydantic import BaseModel, ConfigDict


class SddBaseModel(BaseModel):
    """SDDプロジェクトの基底モデル。

    すべてのドメインモデルはこのクラスを継承する。
    """

    model_config = ConfigDict(
        from_attributes=True,
        str_strip_whitespace=True,
    )


class TimestampMixin(BaseModel):
    """タイムスタンプ用Mixin。"""

    created_at: datetime = datetime.now()
    updated_at: datetime = datetime.now()
