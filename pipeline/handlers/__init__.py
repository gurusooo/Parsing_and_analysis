from pipeline.base import Handler


def build_pipeline() -> Handler:
    from pipeline.handlers.load_csv import LoadCSVHandler
    from pipeline.handlers.drop_columns import DropUnusedColumnsHandler
    from pipeline.handlers.target import TargetExtractionHandler
    from pipeline.handlers.features import FeatureEngineeringHandler
    from pipeline.handlers.encode import EncodingHandler
    from pipeline.handlers.to_numpy import ToNumpyHandler
    from pipeline.handlers.save import SaveNpyHandler

    h1 = LoadCSVHandler()
    h2 = DropUnusedColumnsHandler()
    h3 = TargetExtractionHandler()
    h4 = FeatureEngineeringHandler()
    h5 = EncodingHandler()
    h6 = ToNumpyHandler()
    h7 = SaveNpyHandler()

    h1.set_next(h2).set_next(h3).set_next(h4).set_next(h5).set_next(h6).set_next(h7)
    return h1
