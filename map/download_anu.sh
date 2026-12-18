#!/bin/bash
# Download the ANU period map scans (300 dpi TIFFs, "Copyright Expired") with names by series and sheet.
# Generated from map/sheets.csv by the coordinator. Plain bash + curl (macOS built-ins); resumable: re-run to
# continue, and files already complete are skipped. Writes into ./anu-maps/ and a SHA256SUMS file there.
# Usage:  bash download_anu.sh            (all 39 files, about 5.8 GB)
#         bash download_anu.sh HIND1076   (only names starting with HIND1076; the 1945 1:253,440 series)
set -u
mkdir -p anu-maps && cd anu-maps
FILTER="${1:-}"
get() {
  local name="$1" url="$2"
  [[ -n "$FILTER" && "$name" != "$FILTER"* ]] && return
  if [[ -f "$name" && ! -f "$name.part" ]]; then echo "skip  $name"; return; fi
  echo "fetch $name"
  for i in 1 2 3 4 5; do
    if curl -fL --retry 3 -C - -o "$name.part" "$url"; then mv "$name.part" "$name"; return; fi
    echo "  retry $i for $name"; sleep $((i*5))
  done
  echo "FAILED $name" >&2
}
get "GSGS4218_B47J_Pak-La-Ngu_1954.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/0df78917-b79c-4939-a669-b531ceb614d9/content"  # 125.7 MB
get "GSGS4218_B47R_Grik_1952.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/850fa287-06bc-4d93-b48d-d18bec775f4d/content"  # 121.0 MB
get "GSGS4253_2_Pahang-1928_1942.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/5aaff453-b9da-4427-a1aa-7c2d8ee27774/content"  # 195.1 MB
get "GSGS4253_3_Pahang-1928_1942.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/3f88ef45-81f1-49b0-995b-14eae26f301f/content"  # 193.4 MB
get "GSGS4253_4_Pahang-1928_1942.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/4f503eed-384c-4a36-967c-f0bca6900094/content"  # 190.2 MB
get "GSGS4254_1_Kedah-and-Perlis-1932_1942.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/1e116638-d71e-4c69-9b7c-d4d9a64dd7e9/content"  # 194.1 MB
get "GSGS4254_2_Kedah-and-Perlis-1932_1942.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/3b18e318-02a8-4803-86e4-ea5e43b7f73f/content"  # 196.1 MB
get "GSGS4254_3_Kedah-and-Perlis-1932_1942.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/e070eafe-c44c-4361-819c-c3ca5b02850c/content"  # 199.8 MB
get "GSGS4254_4_Kedah-and-Perlis-1932_1942.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/5a4c168b-245f-4979-b11a-c9466bf0b251/content"  # 195.7 MB
get "GSGS4255_1_Perak-1929_1942.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/69bdbe6f-1f51-4289-89c6-384b209dc269/content"  # 184.6 MB
get "GSGS4255_2_Perak-1929_1942.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/3b493f78-830d-4f85-b1ea-1c54b02075e9/content"  # 187.0 MB
get "GSGS4255_3_Perak-1929_1942.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/b6b1a7e6-e241-4ff3-802b-53c2797519fc/content"  # 181.7 MB
get "GSGS4255_4_Perak-1929_1942.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/a97f35e0-228e-455f-9412-d85e310c1a13/content"  # 189.1 MB
get "GSGS4255_5_Perak-1929_1942.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/ec211b59-cd8c-42e2-944c-eafa67dd8692/content"  # 188.8 MB
get "GSGS4255_6_Perak-1929_1942.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/a3a87ea1-829d-436e-9949-5066bb0ce6fa/content"  # 191.0 MB
get "GSGS4255_7_Perak-1929_1942.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/7ab689c5-8856-418a-8b07-3154a65a496c/content"  # 189.9 MB
get "GSGS4255_8_Perak-1929_1942.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/344f2160-5fbf-4ef5-81dd-7cbd5cfd017b/content"  # 189.3 MB
get "HIND1076_2E_Alor-Star_1945.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/b82dcc6f-4053-4b2d-b281-742e088ee3df/content"  # 117.5 MB
get "HIND1076_2F_Yala_1944.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/3618a68a-73f6-41a4-a509-a389930f1535/content"  # 119.0 MB
get "HIND1076_2G_Kota-Bharu_1944.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/5d712ca7-5126-4542-88a8-047d3ed5df34/content"  # 136.0 MB
get "HIND1076_2I_Penang_1945.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/d8505d18-f976-41fe-866c-50a2b78d0a2b/content"  # 116.7 MB
get "HIND1076_2J_Grik_1944.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/4ee727f9-dc85-4f15-a500-df19fd1b0ab4/content"  # 128.9 MB
get "HIND1076_2K_Tanah-Merah_1944.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/c3b57d11-0041-452a-b766-6780e1e11eb0/content"  # 129.0 MB
get "HIND1076_2L_Kuala-Trengganu_1944.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/19b6c415-e1d6-4b73-87f8-38681b54f48b/content"  # 126.6 MB
get "HIND1076_2M_Matang_1945.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/f05d0222-ad93-48dd-8aa3-5f6b7c7229c4/content"  # 115.7 MB
get "HIND1076_2N_Ipoh_1945.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/7f4e5c85-c4f9-4e75-bd78-13ccb70a572d/content"  # 116.9 MB
get "HIND1076_2O_Kuala-Lipis_1944.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/dba7fd7e-b732-4793-913b-bc213610b929/content"  # 119.9 MB
get "HIND1076_2P_Chukai_1944.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/a9659572-113c-41b5-867a-c5829f63b9ea/content"  # 126.4 MB
get "HIND1076_3A_Bagan-Datoh_1944.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/940b501d-2842-4972-bc94-2b76370eb0fb/content"  # 114.7 MB
get "HIND1076_3B_Kuala-Lumpur_1945.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/d759b5fb-2078-4d60-8826-7674d29a1f6d/content"  # 126.3 MB
get "HIND1076_3C_Temerloh_1945.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/dae3426e-ccfa-4409-8e4a-87a5887dc403/content"  # 126.3 MB
get "HIND1076_3D_Kuantan_1944.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/13893ad3-3c11-4683-91e4-ec67550ecdd4/content"  # 125.5 MB
get "HIND1076_3F_Port-Dickson_1945.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/a0ea8809-8a6a-4c11-88ce-32eb97c5744f/content"  # 104.6 MB
get "HIND1076_3GK_Malacca_1944.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/a5d4097d-c1d3-473e-9ba6-25a8c8a3aeb2/content"  # 154.0 MB
get "HIND1076_3H_Mersing_1945.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/efad4a52-0208-4abe-9f01-24730c242639/content"  # 127.2 MB
get "HIND1076_3L_Singapore_1945.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/1aa5fbfa-35f1-4e93-a18a-049e5cc8ed1e/content"  # 107.5 MB
get "HIND1076_4E_Pulau-Tioman_1944.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/b830918d-efad-4921-ae97-7fa1c010047d/content"  # 121.2 MB
get "HIND1076_4I_Sedili-Besar_1944.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/cfcfa896-95cf-4210-92fc-d53629ec5b7f/content"  # 109.1 MB
get "L509_NB473_Changwat-Songkhla_1964.tif" "https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/9e7cc423-c26f-4159-af7b-bb4f43fc7fae/content"  # 165.0 MB
shasum -a 256 *.tif > SHA256SUMS
echo "done: $(ls *.tif | wc -l) files"
