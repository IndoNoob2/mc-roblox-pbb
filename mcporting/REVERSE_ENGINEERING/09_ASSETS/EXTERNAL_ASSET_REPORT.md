# EXTERNAL ASSET & SERVICE DEPENDENCY REPORT (PHASE 8)

> **Compliance Statement:** Zero external assets were downloaded, scraped, bypassed, or extracted from private Roblox endpoints. This report strictly documents references observed statically inside the Edit DataModel and script sources.

## 1. Classification Summary

| Classification | Scope | Count / Metric | Status |
|---|---|---:|---|
| `AVAILABLE` (Local Geometry & Rigs) | Parts/Wedges/Unions/Models/8 KeyframeSequences inside DataModel | `259,214` instances (`8` local animations) | `VERIFIED` |
| `EXTERNAL` / `REPLACEMENT_REQUIRED` | Unique `rbxassetid://` & Roblox catalog/texture/mesh/audio/sprite IDs | `5,172` unique Asset IDs (`31,764` total refs) | `VERIFIED` |
| `EXTERNAL` (Third-Party Module `require(assetId)`) | `Workspace.HD Admin.Settings.Loader -> require(3239236979)` and `ServerStorage.ThirdParty.RorianBraviary.RBModule -> require(512475604)` | `2` opaque external modules | `RESTRICTED` / `UNKNOWN` |
| `EXTERNAL` (External HTTP Endpoints) | Discord webhooks (2 legacy URLs in scripts), `roblox.plus:2052/proxy/catalog/json` (RorianBraviary), `http://google.com` connectivity check, legacy `roblox.com/Thumbs/*` URLs | `5+` external domains | `VERIFIED` (code refs) / `UNKNOWN` (live availability) |
| `EXTERNAL` (Roblox Cloud Platform IDs) | Places (`5359699923`, `5471671498`, `5471699911`), GamePasses, Developer Products, Badges, Group IDs in `ServerStorage.src.Assets` & `JoinBadgeScript`/`MetOwnerBadgeScript` | See Section 3 | `VERIFIED` (IDs) / `RESTRICTED` (external ownership) |

## 2. External Numeric `require(assetId)` Modules (CRITICAL BLIND SPOTS)

| Script Path | Call | Purpose (Inferred/Verified) | Static Readability |
|---|---|---|---|
| `Workspace.HD Admin.Settings.Loader` | `require(3239236979)` | Official HD Admin cloud MainModule loader | `RESTRICTED` / `EXTERNAL` (source not in place) |
| `ServerStorage.ThirdParty.RorianBraviary.RBModule` | `require(512475604)` | Third-party catalog/UI helper module for RorianBraviary clothing shop | `RESTRICTED` / `EXTERNAL` (source not in place) |

## 3. Hardcoded External IDs in `ServerStorage.src.Assets` (VERIFIED)

Extracted verbatim from `ServerStorage.src.Assets` (`SCR_0474`, 272 lines):
```lua
local assets = {}

assets.musicId = {
	ContinueScreen = 140125260739338,--424126550 --continue_or_newgame_ost
}

-- Group Place / Animation / Dev Product / Game Pass / Badge IDs
assets.placeId = {
	Main = 5359699923,
	Battle = 5471671498,
	Trade = 5471699911,
}
assets.animationId = {
	IntroSleep = 5701433086,
	IntroSit = 5701437935,
	NPCIdle = 5701442594,
	NPCWalk = 180426354,
	NPCWave = 5701447295,
	NPCDance1 = 5225414792,
	NPCDance2 = 5225468522,
	NPCDance3 = 5225475405,
	NPCBreakDance = 306148721,
	NurseBow = 5701452376,
	Run = 5701227498,
	RodIdle = 5701459580,
	RodCast = 5701466431,
	RodReel = 5701469360,
	ThrowBall = 5701472430,
	FlipSign = 487020329,
	cmJump = 5701476768,
	cmHats = 5701482163,
	profChange = 5701487324,
	profTurn = 511931937,
	absolIdle = 511928988,
	absolRun = 511929158,
	absolSniff = 511929493,
	palkiaIdle = 4547282641,
	palkiaHover = 511934380,
	-----------------
	palkiaRoarAir = 511931215,
	palkiaRoarGround = 511931439,
	dialgaIdle = 511929887,
	dialgaHover = 511929684,
	dialgaRoarAir = 511930285,
	dialgaRoarGround = 511930447,
	EatSushi = 5701497294,
	Sit = 5701502334,
	Carry = 5701507783,
	heatranIdle = 656121515,
	heatranRoar = 656121835,
	jhatIdle = 666202798,
	jhatAction = 4650383815,
	
	raikouRun = 668565694,
	enteiRun = 668566185,
	suicuneRun = 668566581,
	
	h_idle = 5701512586,
	h_mount = 5701515398,
	h_forward = 5701518044,
	h_backward = 5701521582,
	h_left = 5701525000,
	h_right = 5701529448,
	
	
	-- R15
	R15_IntroSleep = 5454963042,
	R15_IntroWake = 5454965590,
	R15_IntroTossClock = 5454971775,
	
	R15_Idle = 5454979527,
	R15_Run = 5454984332,
	R15_ThrowBall = 5454987200,
	R15_Sit = 5454990357,
	R15_Sushi = 5454993346,
	
	R15_RodIdle = 5454997527,
	R15_RodCast = 5454999597,
	R15_RodReel = 5455002179,
	
	R15_Carry = 5455004889,
}

--ORIGINAL GAMEPASSES FROM BRICK BRONZE, I HAVENT MADE ONE YET
assets.productId = {
	Starter = 1056322923,
	TenBP = 1056323860,
	FiftyBP = 1056324755,
	UMV1 = 1056326163,
	UMV3 = 1056326993,
	UMV6 = 1056327731,
	_10kP  = 1056329484, -- 20 R$
	_50kP  = 1056330156, -- 85 R$
	_100kP = 1056330764, -- 150 R$
	_200kP = 1056332434, -- 275 R$
	PBSpins1 = 1056334226,
	PBSpins5 = 1056335138,
	PBSpins10 = 1056336440,
	AshGreninja = 1056337796,
	Hoverboard = 1056338819,
	MasterBall = 1056340168,
	RoPowers = {
		{ 1057673873, 1057673873 },
		{ 1057673873, 1057673873 },
		{ 1057673873, 1057673873 },
		
		{ 1057673873, 1057673873 },
		{ 1057673873, },
		{ 1057673873, },
		{ 1057673873, }
	},
}

--ORIGINAL GAMEPASSES FROM BRICK BRONZE, I HAVENT MADE ONE YET
assets.passId = {
	ExpShare = 11019559,
	MoreBoxes = 11020960,
	ShinyCharm = 11019463,
	AbilityCharm = 11019399,
	OvalCharm = 11019443,
	StatViewer = 11020940,
	RoamingCharm = 11019427,
	ThreeStamps = 11020976,
}
--BADGES DO NOT WORK, I DONT HAVE THE ROBUX TO PURCHASE THEM SORRY
assets.badgeId = {
	Gym1 = 192383323,
	Gym2 = 288091396,
	Gym3 = 472476117,
	Gym4 = 512924091,
	Gym5 = 620490478,
	Gym6 = 668968355,
	DexCompletion = {
		{100, 687781576},
		{250, 687782030},
		{400, 687782269},
		{550, 688159425},
	}
}
assets.badgeImageId = {
	5598105574,
	5598105490,
	5598111508,
	5598105305,
	5598106203,
	5598105158,
	5697811186,
	5697811019,
}


--
```

*(Note: Full `Assets.luau` audit including remaining product/badge/pass IDs is cross-referenced in D1 and `06_DATABASE/GAME_DATA_CATALOG.md`.)*

## 4. External HTTP / Webhook References Found in Source

| URL / Endpoint Pattern | Source Context | Porting / Security Impact |
|---|---|---|
| `https://discordapp.com/api/webhooks/253213381601918976/<REDACTED>` | Legacy webhook URL in server script (see D6/Audit) | Must be stripped/replaced; security risk if live |
| `https://discordapp.com/api/webhooks/746045672968552560/<REDACTED>` | Legacy webhook URL in server script (see D6/Audit) | Must be stripped/replaced; security risk if live |
| `http://roblox.plus:2052/proxy/catalog/json?...` | `ServerStorage.ThirdParty.RorianBraviary.RBModule` | Defunct/external Roblox catalog proxy; incompatible with Bedrock |
| `http://google.com` | `RorianBraviary.RBModule:L98` | HTTP enabled probe |
| `http://www.roblox.com/Thumbs/Avatar.ashx?...` / `Asset.ashx` | Legacy avatar thumbnail endpoints (deprecated on Roblox) | Incompatible with Bedrock |
| Reference Comments (`pokemonshowdown.com`, `veekun/pokedex`, `SatheeshJM/Ascii85`, `computercraft.info/rc4`) | Attribution comments only (not runtime HTTP calls) | Informational provenance only |

## 5. Legal & Technical Porting Constraints for Assets
- **100% of Pokémon sprites (`3,361` sheets in `GifData`), cries (`802+65` clips), music (`56+` tracks), and Roblox catalog clothing/meshes (`15,716` mesh refs, `1,792` clothing refs)** are external Roblox asset IDs and/or third-party IP.
- For Minecraft Bedrock porting, **every visual and audio asset** is classified `REPLACEMENT_REQUIRED`: custom Bedrock resource-pack models, animations, textures, UI icons, and `.ogg` audio must be authored or legally licensed independently.