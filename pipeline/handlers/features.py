import re
import pandas as pd

from pipeline.base import Handler
from pipeline.context import PipelineContext


class FeatureEngineeringHandler(Handler):
    def _process(self, context: PipelineContext) -> PipelineContext:
        raw = context.df.copy()

        raw["sex"] = raw["Пол, возраст"].str.contains("Мужчина").astype(float)

        age = (
            raw["Пол, возраст"]
            .str.extract(r"(\d+)\s+лет|\s(\d+)\s+года|\s(\d+)\s+год")
            .bfill(axis=1)
            .iloc[:, 0]
        )

        age = pd.to_numeric(age, errors="coerce")
        age = age.fillna(age.median())
        raw["age"] = age

        def parse_experience(text: str) -> float:
            if not isinstance(text, str):
                return 0.0

            years = re.search(r"(\d+)\s+лет", text)
            months = re.search(r"(\d+)\s+месяц", text)

            total = 0
            if years:
                total += int(years.group(1)) * 12
            if months:
                total += int(months.group(1))
            return float(total)

        raw["experience_months"] = raw[
            "Опыт (двойное нажатие для полной версии)"
        ].apply(parse_experience)

        raw["city"] = raw["Город"].str.split(",").str[0].str.strip()

        raw["employment_type"] = raw["Занятость"]
        raw["schedule_type"] = raw["График"]

        context.df = raw[
            [
                "sex",
                "age",
                "experience_months",
                "city",
                "employment_type",
                "schedule_type",
            ]
        ]

        return context
