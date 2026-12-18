// In Power BI Desktop, create text parameter ModelFolder with the full local
// path to model-data; then create function LoadCsv using this Advanced Editor code.
(file as text, types as list) as table =>
let
    Source = Csv.Document(File.Contents(ModelFolder & "\" & file & ".csv"),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, types, "en-US")
in
    Typed
