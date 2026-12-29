#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p data
curl -fsSL -o data/hillstrom.csv "https://raw.githubusercontent.com/W-Tran/uplift-modelling/master/data/hillstrom/Kevin_Hillstrom_MineThatData_E-MailAnalytics_DataMiningChallenge_2008.03.20.csv"
