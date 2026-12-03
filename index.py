
import { DynamoDBClient } from "@aws-sdk/client-dynamodb";
import { DynamoDBDocumentClient, QueryCommand } from "@aws-sdk/lib-dynamodb";

const client = new DynamoDBClient({});
const docClient = DynamoDBDocumentClient.from(client);

const TABLE_NAME = process.env.TABLE_NAME || "SectorQuotes";

export const handler = async (event) => {

    // Extract query parameters from API Gateway
    const queryParams = event.queryStringParameters || {};
    const { symbol, startDate, endDate } = queryParams;

    if (!symbol) {
        return {
            statusCode: 400,
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                error: "Missing required query parameter: 'symbol' (e.g., ?symbol=XLK)"
            })
        };
    }

    try {
        let keyConditionExpression = "#sym = :symVal";

        let expressionAttributeNames = {
            "#sym": "symbol"
        };

        let expressionAttributeValues = {
            ":symVal": symbol.toUpperCase()
        };

        // Handle optional date range filtering
        if (startDate && endDate) {
            keyConditionExpression += " AND #dt BETWEEN :startDate AND :endDate";
            expressionAttributeNames["#dt"] = "date";
            expressionAttributeValues[":startDate"] = startDate;
            expressionAttributeValues[":endDate"] = endDate;

        } else if (startDate) {
            keyConditionExpression += " AND #dt >= :startDate";
            expressionAttributeNames["#dt"] = "date";
            expressionAttributeValues[":startDate"] = startDate;

        } else if (endDate) {
            keyConditionExpression += " AND #dt <= :endDate";
            expressionAttributeNames["#dt"] = "date";
            expressionAttributeValues[":endDate"] = endDate;
        }

        const command = new QueryCommand({
            TableName: TABLE_NAME,
            KeyConditionExpression: keyConditionExpression,
            ExpressionAttributeNames: expressionAttributeNames,
            ExpressionAttributeValues: expressionAttributeValues,
            ScanIndexForward: true
        });

        const response = await docClient.send(command);

        const result = {
            symbol: symbol.toUpperCase(),
            count: response.Items.length,
            data: response.Items
        };

        console.log(result);

        return {
            statusCode: 200,
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(result, null, 2)
        };

    } catch (e) {
        console.log(e);

        return {
            statusCode: 500,
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ error: e.message })
        };
    }
};

