// Chào Ngày Mới Khoẻ Mạnh
export const CHAPTER_SCRIPT = {
 "n": 30,
 "id": "cothe-ch30",
 "v": 2,
 "icon": "🌅",
 "cast": [
  "lichnho",
  "minh",
  "may",
  "nhim",
  "bap"
 ],
 "props": {
  "object1": {
   "model": "lich",
   "zone": "a",
   "at": [
    -12,
    0.74,
    -0.61
   ],
   "scale": 1.18,
   "hidden": true
  },
  "page1": {
   "model": "trangbay",
   "zone": "a",
   "at": [
    -12.38,
    1.48,
    -0.84
   ],
   "scale": 1.2,
   "hidden": true
  },
  "object2": {
   "model": "lich",
   "zone": "a",
   "at": [
    -12,
    0.74,
    -0.61
   ],
   "scale": 1.68,
   "hidden": true
  },
  "object3": {
   "model": "tim",
   "zone": "b",
   "at": [
    0,
    0.74,
    -0.61
   ],
   "scale": 1.68,
   "hidden": true
  },
  "side3": {
   "model": "dongHo",
   "zone": "b",
   "at": [
    0.61,
    0.41,
    -0.28
   ],
   "scale": 0.79,
   "hidden": true
  },
  "object4": {
   "model": "lich",
   "zone": "c",
   "at": [
    12,
    0.74,
    -0.61
   ],
   "scale": 1.68,
   "hidden": true
  },
  "side4": {
   "model": "banChai",
   "zone": "c",
   "at": [
    12.61,
    0.41,
    -0.28
   ],
   "scale": 0.79,
   "hidden": true
  },
  "object5": {
   "model": "denmam",
   "zone": "c",
   "at": [
    12,
    0.48,
    -0.62
   ],
   "scale": 1.35,
   "hidden": true
  },
  "page5": {
   "model": "trangbay",
   "zone": "c",
   "at": [
    11.62,
    1.48,
    -0.84
   ],
   "scale": 1.2,
   "hidden": true
  },
  "gift": {
   "model": "sohon",
   "zone": "c",
   "at": [
    12,
    0.53,
    -0.5
   ],
   "scale": 1.41,
   "hidden": true
  }
 },
 "sharedProps": [
  "lich",
  "trangbay",
  "tim",
  "dongHo",
  "banChai",
  "denmam",
  "sohon"
 ],
 "dress": [],
 "scenes": [
  {
   "zone": "a",
   "title": "Bình minh trên biển",
   "light": "morning",
   "travelMs": 4810,
   "camera": {
    "target": [
     -12,
     0.91,
     -0.6
    ],
    "dist": 4.31,
    "yaw": 0,
    "pitch": 5,
    "fov": 41
   },
   "close": {
    "target": [
     -12,
     0.91,
     -0.6
    ],
    "dist": 4.31,
    "yaw": 0,
    "pitch": 5,
    "fov": 41
   },
   "auto": false,
   "startActors": {
    "com": {
     "x": -13.120000000000001,
     "z": -0.21,
     "yaw": 22
    },
    "lichnho": {
     "x": -10.879999999999999,
     "z": -0.32,
     "yaw": -22
    },
    "sao": {
     "x": -11.12,
     "y": 1.27,
     "z": -0.72,
     "yaw": -15
    },
    "minh": {
     "x": -9.94,
     "z": -0.47,
     "yaw": -20.6
    },
    "may": {
     "x": -14.07,
     "z": -0.64,
     "yaw": 20.7
    }
   },
   "setup": [
    [
     "show",
     "object1"
    ]
   ],
   "cham": [
    {
     "goc": "t1.c1",
     "at": "sao",
     "d": [
      0,
      0.24,
      0
     ]
    },
    {
     "goc": "t1.c2",
     "at": "minh",
     "d": [
      0,
      0.5,
      0
     ]
    },
    {
     "goc": "t1.c3",
     "at": "may",
     "d": [
      0,
      0.5,
      0
     ]
    }
   ],
   "beats": [
    {
     "goc": "t1.l1",
     "do": [
      [
       "pose",
       "com",
       "idle",
       [
        -12,
        2
       ],
       true
      ],
      [
       "emit",
       "sparkle",
       [
        -12,
        0.74,
        -0.61
       ],
       {
        "n": 16,
        "area": [
         0.37,
         0.29,
         0.13
        ]
       }
      ],
      [
       "put",
       "page1",
       [
        -14.2,
        1.9,
        -1
       ],
       null,
       0,
       0
      ],
      [
       "put",
       "page1",
       [
        -12.27,
        1.45,
        -0.68
       ],
       null,
       1430,
       0.32
      ]
     ]
    },
    {
     "goc": "t1.l2",
     "do": [
      [
       "pose",
       "lichnho",
       "holdShow",
       [
        -12,
        2
       ],
       true
      ],
      [
       "turn",
       "object1",
       [
        0,
        -15,
        0
       ],
       880,
       [
        0,
        6,
        0
       ]
      ],
      [
       "hide",
       "page1"
      ]
     ],
     "focus": {
      "target": [
       -12,
       0.81,
       -0.58
      ],
      "dist": 3.31,
      "yaw": 4,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t1.l3",
     "do": [
      [
       "pose",
       "minh",
       "cheer",
       [
        -12,
        2
       ],
       true
      ],
      [
       "turn",
       "object1",
       [
        0,
        0,
        0
       ],
       580,
       [
        0,
        -15,
        0
       ]
      ],
      [
       "glow",
       "object1",
       0.37,
       550,
       0
      ]
     ],
     "focus": {
      "target": [
       -10.887599999999999,
       0.84,
       -0.54
      ],
      "dist": 3.69,
      "yaw": 6,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t1.l4",
     "do": [
      [
       "pose",
       "may",
       "cheer",
       [
        -12,
        2
       ],
       true
      ],
      [
       "fly",
       "sao",
       [
        -12.72,
        1.31,
        -0.63
       ],
       [
        -12,
        2
       ],
       0.85
      ]
     ],
     "focus": {
      "target": [
       -13.1178,
       0.84,
       -0.54
      ],
      "dist": 3.69,
      "yaw": -6,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t1.l5",
     "do": [
      [
       "pose",
       "lichnho",
       "cheer",
       [
        -12,
        2
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       -12,
       0.81,
       -0.58
      ],
      "dist": 3.31,
      "yaw": 4,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t1.l6",
     "do": [
      [
       "pose",
       "com",
       "cheer",
       [
        -12,
        2
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       -12.5264,
       0.83,
       -0.56
      ],
      "dist": 3.81,
      "yaw": -4,
      "pitch": 5,
      "fov": 41
     }
    }
   ]
  },
  {
   "zone": "a",
   "title": "Năm thói quen vàng",
   "light": "day",
   "travelMs": 4810,
   "camera": {
    "target": [
     -12,
     0.91,
     -0.6
    ],
    "dist": 5.04,
    "yaw": 0,
    "pitch": 5,
    "fov": 41
   },
   "close": {
    "target": [
     -12,
     0.91,
     -0.6
    ],
    "dist": 5.04,
    "yaw": 0,
    "pitch": 5,
    "fov": 41
   },
   "auto": false,
   "startActors": {
    "com": {
     "x": -13.120000000000001,
     "z": -0.21,
     "yaw": 22
    },
    "lichnho": {
     "x": -10.879999999999999,
     "z": -0.32,
     "yaw": -22
    },
    "sao": {
     "x": -11.12,
     "y": 1.27,
     "z": -0.72,
     "yaw": -15
    },
    "minh": {
     "x": -9.94,
     "z": -0.47,
     "yaw": -20.6
    },
    "nhim": {
     "x": -14.07,
     "z": -0.64,
     "yaw": 20.7
    },
    "bap": {
     "x": -9.03,
     "z": -0.47,
     "yaw": -29.700000000000003
    }
   },
   "setup": [
    [
     "hide",
     "object1"
    ],
    [
     "hide",
     "page1"
    ],
    [
     "show",
     "object2"
    ]
   ],
   "cham": [
    {
     "goc": "t2.c1",
     "at": "minh",
     "d": [
      0,
      0.5,
      0
     ]
    },
    {
     "goc": "t2.c2",
     "at": "nhim",
     "d": [
      0,
      0.5,
      0
     ]
    },
    {
     "goc": "t2.c3",
     "at": "bap",
     "d": [
      0,
      0.5,
      0
     ]
    }
   ],
   "beats": [
    {
     "goc": "t2.l1",
     "do": [
      [
       "pose",
       "com",
       "cheer",
       [
        -12,
        2
       ],
       true
      ],
      [
       "emit",
       "sparkle",
       [
        -12,
        0.74,
        -0.61
       ],
       {
        "n": 16,
        "area": [
         0.37,
         0.29,
         0.13
        ]
       }
      ]
     ]
    },
    {
     "goc": "t2.l2",
     "do": [
      [
       "pose",
       "minh",
       "cheer",
       [
        -12,
        2
       ],
       true
      ],
      [
       "turn",
       "object2",
       [
        0,
        -15,
        0
       ],
       880,
       [
        0,
        6,
        0
       ]
      ]
     ],
     "focus": {
      "target": [
       -10.887599999999999,
       0.84,
       -0.54
      ],
      "dist": 3.69,
      "yaw": 6,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t2.l3",
     "do": [
      [
       "pose",
       "minh",
       "reachTouch",
       [
        -12,
        2
       ],
       true
      ],
      [
       "turn",
       "object2",
       [
        0,
        0,
        0
       ],
       580,
       [
        0,
        -15,
        0
       ]
      ],
      [
       "glow",
       "object2",
       0.37,
       550,
       0
      ]
     ],
     "focus": {
      "target": [
       -10.887599999999999,
       0.84,
       -0.54
      ],
      "dist": 3.69,
      "yaw": 6,
      "pitch": 5,
      "fov": 41
     },
     "interactive": {
      "hint": "Chạm vào ngôi sao trên lịch để ghi thói quen tốt.",
      "doneText": "Việc nhỏ làm đều mỗi ngày sẽ thành thói quen.",
      "focus": {
       "target": [
        -12,
        0.78,
        -0.63
       ],
       "dist": 2.76,
       "yaw": 0,
       "pitch": 5,
       "fov": 41
      },
      "onDone": [
       [
        "glow",
        "object2",
        0.37,
        550,
        0
       ],
       [
        "emit",
        "sparkle",
        [
         -12,
         0.74,
         -0.61
        ],
        {
         "n": 16,
         "area": [
          0.37,
          0.29,
          0.13
         ]
        }
       ],
       [
        "pose",
        "com",
        "cheer",
        [
         -12,
         2
        ],
        true
       ]
      ],
      "type": "tap",
      "seq": false,
      "targets": [
       {
        "at": [
         -12,
         0.656,
         -0.34
        ],
        "size": 88,
        "times": 1,
        "each": [
         [
          "emit",
          "sparkle",
          [
           -12,
           0.656,
           -0.34
          ],
          {
           "n": 16,
           "area": [
            0.37,
            0.29,
            0.13
           ]
          }
         ],
         [
          "glow",
          "object2",
          0.37,
          550,
          0
         ]
        ]
       }
      ]
     }
    },
    {
     "goc": "t2.l4",
     "do": [
      [
       "pose",
       "minh",
       "pointAt",
       [
        -12,
        2
       ],
       true
      ],
      [
       "fly",
       "sao",
       [
        -12.72,
        1.31,
        -0.63
       ],
       [
        -12,
        2
       ],
       0.85
      ]
     ],
     "focus": {
      "target": [
       -10.887599999999999,
       0.84,
       -0.54
      ],
      "dist": 3.69,
      "yaw": 6,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t2.l5",
     "do": [
      [
       "pose",
       "nhim",
       "cheer",
       [
        -12,
        2
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       -13.1178,
       0.84,
       -0.54
      ],
      "dist": 3.69,
      "yaw": -6,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t2.l6",
     "do": [
      [
       "pose",
       "bap",
       "cheer",
       [
        -12,
        2
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       -10.3962,
       0.84,
       -0.54
      ],
      "dist": 3.69,
      "yaw": 6,
      "pitch": 5,
      "fov": 41
     }
    }
   ],
   "leave": [
    [
     "hide",
     "object1"
    ]
   ]
  },
  {
   "zone": "b",
   "title": "Tập thể dục trên cát",
   "light": "day",
   "travelMs": 4810,
   "camera": {
    "target": [
     0,
     0.91,
     -0.6
    ],
    "dist": 5.04,
    "yaw": 0,
    "pitch": 5,
    "fov": 41
   },
   "close": {
    "target": [
     0,
     0.91,
     -0.6
    ],
    "dist": 5.04,
    "yaw": 0,
    "pitch": 5,
    "fov": 41
   },
   "auto": false,
   "startActors": {
    "com": {
     "x": -1.12,
     "z": -0.21,
     "yaw": 22
    },
    "lichnho": {
     "x": 1.12,
     "z": -0.32,
     "yaw": -22
    },
    "sao": {
     "x": 0.88,
     "y": 1.27,
     "z": -0.72,
     "yaw": -15
    },
    "minh": {
     "x": 2.06,
     "z": -0.47,
     "yaw": -20.6
    },
    "nhim": {
     "x": -2.07,
     "z": -0.64,
     "yaw": 20.7
    },
    "bap": {
     "x": 2.97,
     "z": -0.47,
     "yaw": -29.700000000000003
    }
   },
   "setup": [
    [
     "hide",
     "object1"
    ],
    [
     "hide",
     "page1"
    ],
    [
     "hide",
     "object2"
    ],
    [
     "show",
     "object3"
    ]
   ],
   "cham": [
    {
     "goc": "t3.c1",
     "at": "bap",
     "d": [
      0,
      0.5,
      0
     ]
    },
    {
     "goc": "t3.c2",
     "at": "minh",
     "d": [
      0,
      0.5,
      0
     ]
    },
    {
     "goc": "t3.c3",
     "at": "sao",
     "d": [
      0,
      0.24,
      0
     ]
    }
   ],
   "beats": [
    {
     "goc": "t3.l1",
     "do": [
      [
       "pose",
       "com",
       "wave",
       [
        0,
        2
       ],
       true
      ],
      [
       "emit",
       "sparkle",
       [
        0,
        0.74,
        -0.61
       ],
       {
        "n": 16,
        "area": [
         0.37,
         0.29,
         0.13
        ]
       }
      ]
     ]
    },
    {
     "goc": "t3.l2",
     "do": [
      [
       "pose",
       "bap",
       "cheer",
       [
        0,
        2
       ],
       true
      ],
      [
       "turn",
       "object3",
       [
        0,
        -15,
        0
       ],
       880,
       [
        0,
        6,
        0
       ]
      ],
      [
       "delay",
       0,
       [
        "size",
        "object3",
        1.13,
        360,
        1
       ]
      ],
      [
       "delay",
       380,
       [
        "size",
        "object3",
        1,
        380,
        1.13
       ]
      ],
      [
       "delay",
       890,
       [
        "size",
        "object3",
        1.13,
        360,
        1
       ]
      ],
      [
       "delay",
       1270,
       [
        "size",
        "object3",
        1,
        380,
        1.13
       ]
      ],
      [
       "delay",
       1780,
       [
        "size",
        "object3",
        1.13,
        360,
        1
       ]
      ],
      [
       "delay",
       2160,
       [
        "size",
        "object3",
        1,
        380,
        1.13
       ]
      ],
      [
       "pose",
       "com",
       "cheer",
       [
        0,
        2
       ],
       true
      ],
      [
       "pose",
       "minh",
       "cheer",
       [
        0,
        2
       ],
       true
      ],
      [
       "pose",
       "bap",
       "cheer",
       [
        0,
        2
       ],
       true
      ],
      [
       "pose",
       "nhim",
       "cheer",
       [
        0,
        2
       ],
       true
      ],
      [
       "show",
       "side3"
      ],
      [
       "glow",
       "side3",
       0.37,
       550,
       0
      ]
     ],
     "focus": {
      "target": [
       1.6038000000000001,
       0.84,
       -0.54
      ],
      "dist": 3.69,
      "yaw": 6,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t3.l3",
     "do": [
      [
       "pose",
       "minh",
       "cheer",
       [
        0,
        2
       ],
       true
      ],
      [
       "turn",
       "object3",
       [
        0,
        0,
        0
       ],
       580,
       [
        0,
        -15,
        0
       ]
      ],
      [
       "glow",
       "object3",
       0.37,
       550,
       0
      ],
      [
       "put",
       "side3",
       [
        0.42,
        1.03,
        -0.22
       ],
       null,
       1100,
       0.24
      ]
     ],
     "focus": {
      "target": [
       1.1124,
       0.84,
       -0.54
      ],
      "dist": 3.69,
      "yaw": 6,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t3.l4",
     "do": [
      [
       "pose",
       "com",
       "cheer",
       [
        0,
        2
       ],
       true
      ],
      [
       "fly",
       "sao",
       [
        -0.72,
        1.31,
        -0.63
       ],
       [
        0,
        2
       ],
       0.85
      ],
      [
       "put",
       "side3",
       [
        -0.52,
        0.39,
        -0.35
       ],
       null,
       880,
       0.21
      ]
     ]
    },
    {
     "goc": "t3.l5",
     "do": [
      [
       "pose",
       "nhim",
       "cheer",
       [
        0,
        2
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       -1.1178,
       0.84,
       -0.54
      ],
      "dist": 3.69,
      "yaw": -6,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t3.l6",
     "do": [
      [
       "pose",
       "sao",
       "cheer",
       [
        0,
        2
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       0.41359999999999997,
       0.83,
       -0.56
      ],
      "dist": 3.81,
      "yaw": -4,
      "pitch": 5,
      "fov": 41
     }
    }
   ],
   "leave": [
    [
     "hide",
     "object2"
    ]
   ]
  },
  {
   "zone": "c",
   "title": "Lịch một ngày khoẻ",
   "light": "day",
   "travelMs": 4810,
   "camera": {
    "target": [
     12,
     0.91,
     -0.6
    ],
    "dist": 4.31,
    "yaw": 0,
    "pitch": 5,
    "fov": 41
   },
   "close": {
    "target": [
     12,
     0.91,
     -0.6
    ],
    "dist": 4.31,
    "yaw": 0,
    "pitch": 5,
    "fov": 41
   },
   "auto": false,
   "startActors": {
    "com": {
     "x": 10.879999999999999,
     "z": -0.21,
     "yaw": 22
    },
    "lichnho": {
     "x": 13.120000000000001,
     "z": -0.32,
     "yaw": -22
    },
    "sao": {
     "x": 12.88,
     "y": 1.27,
     "z": -0.72,
     "yaw": -15
    },
    "minh": {
     "x": 14.06,
     "z": -0.47,
     "yaw": -20.6
    },
    "may": {
     "x": 9.93,
     "z": -0.64,
     "yaw": 20.7
    }
   },
   "setup": [
    [
     "hide",
     "object1"
    ],
    [
     "hide",
     "page1"
    ],
    [
     "hide",
     "object2"
    ],
    [
     "hide",
     "object3"
    ],
    [
     "hide",
     "side3"
    ],
    [
     "show",
     "object4"
    ]
   ],
   "cham": [
    {
     "goc": "t4.c1",
     "at": "may",
     "d": [
      0,
      0.5,
      0
     ]
    },
    {
     "goc": "t4.c2",
     "at": "lichnho",
     "d": [
      0,
      0.5,
      0
     ]
    },
    {
     "goc": "t4.c3",
     "at": "minh",
     "d": [
      0,
      0.5,
      0
     ]
    }
   ],
   "beats": [
    {
     "goc": "t4.l1",
     "do": [
      [
       "pose",
       "minh",
       "cheer",
       [
        12,
        2
       ],
       true
      ],
      [
       "emit",
       "sparkle",
       [
        12,
        0.74,
        -0.61
       ],
       {
        "n": 16,
        "area": [
         0.37,
         0.29,
         0.13
        ]
       }
      ]
     ],
     "focus": {
      "target": [
       13.112400000000001,
       0.84,
       -0.54
      ],
      "dist": 3.69,
      "yaw": 6,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t4.l2",
     "do": [
      [
       "pose",
       "lichnho",
       "cheer",
       [
        12,
        2
       ],
       true
      ],
      [
       "turn",
       "object4",
       [
        0,
        -15,
        0
       ],
       880,
       [
        0,
        6,
        0
       ]
      ],
      [
       "show",
       "side4"
      ],
      [
       "glow",
       "side4",
       0.37,
       550,
       0
      ]
     ],
     "focus": {
      "target": [
       12,
       0.81,
       -0.58
      ],
      "dist": 3.31,
      "yaw": 4,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t4.l3",
     "do": [
      [
       "pose",
       "com",
       "gasp",
       [
        12,
        2
       ],
       true
      ],
      [
       "turn",
       "object4",
       [
        0,
        0,
        0
       ],
       580,
       [
        0,
        -15,
        0
       ]
      ],
      [
       "glow",
       "object4",
       0.37,
       550,
       0
      ],
      [
       "put",
       "side4",
       [
        12.42,
        1.03,
        -0.22
       ],
       null,
       1100,
       0.24
      ]
     ],
     "focus": {
      "target": [
       11.4736,
       0.83,
       -0.56
      ],
      "dist": 3.81,
      "yaw": -4,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t4.l4",
     "do": [
      [
       "pose",
       "lichnho",
       "holdShow",
       [
        12,
        2
       ],
       true
      ],
      [
       "fly",
       "sao",
       [
        11.28,
        1.31,
        -0.63
       ],
       [
        12,
        2
       ],
       0.85
      ],
      [
       "put",
       "side4",
       [
        11.48,
        0.39,
        -0.35
       ],
       null,
       880,
       0.21
      ]
     ],
     "interactive": {
      "type": "pick",
      "hint": "Đến tối, mình xếp việc nào vào lịch?",
      "options": [
       "Đi ngủ sớm",
       "Thức chơi khuya"
      ],
      "answer": 0,
      "doneText": "Đi ngủ sớm!",
      "onDone": [
       [
        "glow",
        "object4",
        0.37,
        550,
        0
       ],
       [
        "pose",
        "com",
        "cheer",
        [
         12,
         2
        ],
        true
       ]
      ]
     }
    },
    {
     "goc": "t4.l5",
     "do": [
      [
       "pose",
       "may",
       "cheer",
       [
        12,
        2
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       10.8822,
       0.84,
       -0.54
      ],
      "dist": 3.69,
      "yaw": -6,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t4.l6",
     "do": [
      [
       "pose",
       "lichnho",
       "reachTouch",
       [
        12,
        2
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       12.5264,
       0.83,
       -0.56
      ],
      "dist": 3.81,
      "yaw": -4,
      "pitch": 5,
      "fov": 41
     }
    }
   ],
   "leave": [
    [
     "hide",
     "object3"
    ],
    [
     "hide",
     "side3"
    ]
   ]
  },
  {
   "zone": "c",
   "title": "Ngôi nhà quý nhất",
   "light": "golden",
   "travelMs": 4810,
   "camera": {
    "target": [
     12,
     0.91,
     -0.6
    ],
    "dist": 4.31,
    "yaw": 0,
    "pitch": 5,
    "fov": 41
   },
   "close": {
    "target": [
     12,
     0.91,
     -0.6
    ],
    "dist": 4.31,
    "yaw": 0,
    "pitch": 5,
    "fov": 41
   },
   "auto": false,
   "startActors": {
    "com": {
     "x": 10.879999999999999,
     "z": -0.21,
     "yaw": 22
    },
    "lichnho": {
     "x": 13.120000000000001,
     "z": -0.32,
     "yaw": -22
    },
    "sao": {
     "x": 12.88,
     "y": 1.27,
     "z": -0.72,
     "yaw": -15
    },
    "minh": {
     "x": 14.06,
     "z": -0.47,
     "yaw": -20.6
    },
    "bap": {
     "x": 9.93,
     "z": -0.64,
     "yaw": 20.7
    }
   },
   "setup": [
    [
     "hide",
     "object1"
    ],
    [
     "hide",
     "page1"
    ],
    [
     "hide",
     "object2"
    ],
    [
     "hide",
     "object3"
    ],
    [
     "hide",
     "side3"
    ],
    [
     "hide",
     "object4"
    ],
    [
     "hide",
     "side4"
    ],
    [
     "show",
     "object5"
    ]
   ],
   "cham": [
    {
     "goc": "t5.c1",
     "at": "com",
     "d": [
      0,
      0.5,
      0
     ]
    },
    {
     "goc": "t5.c2",
     "at": "bap",
     "d": [
      0,
      0.5,
      0
     ]
    },
    {
     "goc": "t5.c3",
     "at": "sao",
     "d": [
      0,
      0.24,
      0
     ]
    }
   ],
   "beats": [
    {
     "goc": "t5.l1",
     "do": [
      [
       "pose",
       "lichnho",
       "cheer",
       [
        12,
        2
       ],
       true
      ],
      [
       "emit",
       "sparkle",
       [
        12,
        0.74,
        -0.61
       ],
       {
        "n": 16,
        "area": [
         0.37,
         0.29,
         0.13
        ]
       }
      ]
     ]
    },
    {
     "goc": "t5.l2",
     "do": [
      [
       "pose",
       "minh",
       "cheer",
       [
        12,
        2
       ],
       true
      ],
      [
       "turn",
       "object5",
       [
        0,
        -15,
        0
       ],
       880,
       [
        0,
        6,
        0
       ]
      ]
     ],
     "focus": {
      "target": [
       13.112400000000001,
       0.84,
       -0.54
      ],
      "dist": 3.69,
      "yaw": 6,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t5.l3",
     "do": [
      [
       "pose",
       "com",
       "cheer",
       [
        12,
        2
       ],
       true
      ],
      [
       "turn",
       "object5",
       [
        0,
        0,
        0
       ],
       580,
       [
        0,
        -15,
        0
       ]
      ],
      [
       "glow",
       "object5",
       0.37,
       550,
       0
      ],
      [
       "hide",
       "object5"
      ],
      [
       "show",
       "gift"
      ],
      [
       "glow",
       "gift",
       0.37,
       550,
       0
      ]
     ],
     "focus": {
      "target": [
       11.4736,
       0.83,
       -0.56
      ],
      "dist": 3.81,
      "yaw": -4,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t5.l4",
     "do": [
      [
       "pose",
       "bap",
       "cheer",
       [
        12,
        2
       ],
       true
      ],
      [
       "fly",
       "sao",
       [
        11.28,
        1.31,
        -0.63
       ],
       [
        12,
        2
       ],
       0.85
      ]
     ],
     "focus": {
      "target": [
       10.8822,
       0.84,
       -0.54
      ],
      "dist": 3.69,
      "yaw": -6,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t5.l5",
     "do": [
      [
       "pose",
       "sao",
       "cheer",
       [
        12,
        2
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       12,
       0.81,
       -0.58
      ],
      "dist": 3.31,
      "yaw": 4,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "goc": "t5.l6",
     "do": [
      [
       "pose",
       "lichnho",
       "cheer",
       [
        12,
        2
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       12.5264,
       0.83,
       -0.56
      ],
      "dist": 3.81,
      "yaw": -4,
      "pitch": 5,
      "fov": 41
     }
    },
    {
     "text": "Mấy câu hỏi nhỏ nào!",
     "do": [],
     "interactive": {
      "type": "quiz"
     }
    },
    {
     "goc": "ket",
     "do": [
      [
       "pose",
       "com",
       "cheer",
       [
        12,
        2
       ],
       true
      ],
      [
       "pose",
       "lichnho",
       "wave",
       [
        12,
        2
       ],
       true
      ],
      [
       "emit",
       "confetti",
       [
        12,
        1.66,
        -0.74
       ],
       {
        "n": 27
       }
      ],
      [
       "emit",
       "star",
       [
        12,
        1.62,
        -0.25
       ],
       {
        "n": 42,
        "area": [
         3,
         0.5,
         0.1
        ]
       }
      ]
     ]
    }
   ],
   "leave": [
    [
     "hide",
     "object4"
    ],
    [
     "hide",
     "side4"
    ]
   ]
  }
 ]
}
