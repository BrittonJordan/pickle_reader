#!/usr/bin/env python3


import pickle




def main():


    # path = "/home/britton/Downloads/push2d_existing_data/data/saved_demos/demo_0000.pkl"
    # path = "/home/britton/data_parsing/parsed_data/2026-02-02 - Vandy CAOs (2)/20260202_CAO_1_Resection/retract/push_3.pkl"
    # path = "/home/britton/data_parsing/parsed_data/2026-02-02 - Vandy CAOs (2)/20260202_CAO_2_Resection/cut_0.pkl"
    # path = "/home/britton/data_parsing/parsed_data/2026-01-29-CAO2-JHU/20260129-165245-915333/push_0.pkl"
    path = "/home/britton/PushVIBES/data/DiffDefExposureCentralPushes/context_topdown_DiffDef_Zohre_2026-01-29-15-00-38/episode_000.pkl"

    with open(path, "rb") as handle:
        data = pickle.load(handle)
        print("HERE")

    return 0

if __name__ == "__main__":
    raise SystemExit(main())
