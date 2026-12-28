// Trạm Bơm Trái Tim
export const CHAPTER_SCRIPT = {
 "n": 9,
 "id": "cothe-ch09",
 "v": 2,
 "icon": "💓",
 "cast": [
  "lichnho",
  "dau",
  "minh"
 ],
 "props": {
  "object1": {
   "model": "tim",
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
  "ship1": {
   "model": "tau",
   "zone": "a",
   "at": [
    -12.38,
    1.62,
    -1.4
   ],
   "scale": 0.57,
   "hidden": true
  },
  "object2": {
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
  "ship2": {
   "model": "tau",
   "zone": "b",
   "at": [
    -0.38,
    1.62,
    -1.4
   ],
   "scale": 0.57,
   "hidden": true
  },
  "map": {
   "model": "thanNguoi",
   "zone": "b",
   "at": [
    0,
    0.74,
    -0.94
   ],
   "scale": 1.27,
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
  "ship3": {
   "model": "tau",
   "zone": "b",
   "at": [
    -0.38,
    1.62,
    -1.4
   ],
   "scale": 0.57,
   "hidden": true
  },
  "object4": {
   "model": "tim",
   "zone": "c",
   "at": [
    12,
    0.74,
    -0.61
   ],
   "scale": 1.68,
   "hidden": true
  },
  "ship4": {
   "model": "tau",
   "zone": "c",
   "at": [
    11.62,
    1.62,
    -1.4
   ],
   "scale": 0.57,
   "hidden": true
  },
  "side4": {
   "model": "dongHo",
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
   "model": "sohon",
   "zone": "a",
   "at": [
    -12,
    0.48,
    -0.62
   ],
   "scale": 1.35,
   "hidden": true
  },
  "page5": {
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
  "ship5": {
   "model": "tau",
   "zone": "a",
   "at": [
    -12.38,
    1.62,
    -1.4
   ],
   "scale": 0.57,
   "hidden": true
  }
 },
 "sharedProps": [
  "tim",
  "trangbay",
  "tau",
  "thanNguoi",
  "dongHo",
  "sohon"
 ],
 "dress": [],
 "scenes": [
  {
   "zone": "a",
   "title": "Tim đập thình thịch",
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
    "dau": {
     "x": -9.94,
     "z": -0.47,
     "yaw": -20.6
    },
    "minh": {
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
     "at": "dau",
     "d": [
      0,
      0.5,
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
     "at": "object1",
     "d": [
      0,
      0.13,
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
       "gasp",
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
       "dau",
       "gasp",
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
       "delay",
       0,
       [
        "size",
        "object1",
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
        "object1",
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
        "object1",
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
        "object1",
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
        "object1",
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
        "object1",
        1,
        380,
        1.13
       ]
      ],
      [
       "hide",
       "page1"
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
     "goc": "t1.l3",
     "do": [
      [
       "pose",
       "com",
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
       -12.5264,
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
     "goc": "t1.l4",
     "do": [
      [
       "pose",
       "minh",
       "gasp",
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
       "dau",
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
    },
    {
     "goc": "t1.l7",
     "do": [
      [
       "pose",
       "minh",
       "idle",
       [
        -12,
        2
       ],
       true
      ],
      [
       "put",
       "ship1",
       [
        -12.25,
        1.2,
        -0.74
       ],
       null,
       0,
       0
      ],
      [
       "put",
       "ship1",
       [
        -8.42,
        1.76,
        -1.04
       ],
       null,
       1950,
       0.68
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
    }
   ]
  },
  {
   "zone": "b",
   "title": "Trạm bơm cỡ nắm tay",
   "light": "day",
   "travelMs": 4810,
   "camera": {
    "target": [
     0,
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
     0,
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
    "dau": {
     "x": 2.06,
     "z": -0.47,
     "yaw": -20.6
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
     "ship1"
    ],
    [
     "show",
     "object2"
    ],
    [
     "show",
     "ship2"
    ],
    [
     "show",
     "map"
    ],
    [
     "size",
     "object2",
     0.16666666666666669,
     0
    ],
    [
     "put",
     "object2",
     [
      0.018,
      0.888,
      -0.68
     ],
     null,
     0,
     0
    ]
   ],
   "cham": [
    {
     "goc": "t2.c1",
     "at": "lichnho",
     "d": [
      0,
      0.5,
      0
     ]
    },
    {
     "goc": "t2.c2",
     "at": "dau",
     "d": [
      0,
      0.5,
      0
     ]
    },
    {
     "goc": "t2.c3",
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
     "goc": "t2.l1",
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
      ],
      [
       "put",
       "ship2",
       [
        -1.52,
        1.49,
        -1.6
       ],
       null,
       0,
       0
      ],
      [
       "put",
       "ship2",
       [
        -0.38,
        1.62,
        -1.4
       ],
       null,
       1280,
       0.26
      ]
     ]
    },
    {
     "goc": "t2.l2",
     "do": [
      [
       "pose",
       "lichnho",
       "holdShow",
       [
        0,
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
      ],
      [
       "delay",
       0,
       [
        "size",
        "object2",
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
        "object2",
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
        "object2",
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
        "object2",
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
        "object2",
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
        "object2",
        1,
        380,
        1.13
       ]
      ],
      [
       "hide",
       "map"
      ],
      [
       "put",
       "object2",
       [
        0,
        0.74,
        -0.61
       ],
       null,
       430,
       0
      ],
      [
       "size",
       "object2",
       1,
       520,
       0.16666666666666669
      ]
     ],
     "focus": {
      "target": [
       0,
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
     "goc": "t2.l3",
     "do": [
      [
       "pose",
       "dau",
       "gasp",
       [
        0,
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
       1.1124,
       0.84,
       -0.54
      ],
      "dist": 3.69,
      "yaw": 6,
      "pitch": 5,
      "fov": 41
     },
     "interactive": {
      "hint": "Gõ ba nhịp lên trái tim nhé!",
      "doneText": "Mỗi nhịp, tim lại bơm máu đi.",
      "focus": {
       "target": [
        0,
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
       ]
      ],
      "type": "tap",
      "seq": false,
      "targets": [
       {
        "at": [
         0,
         0.74,
         -0.34
        ],
        "size": 88,
        "times": 3,
        "each": [
         [
          "emit",
          "sparkle",
          [
           0,
           0.74,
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
       "lichnho",
       "reachTouch",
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
      ]
     ]
    },
    {
     "goc": "t2.l5",
     "do": [
      [
       "pose",
       "sao",
       "gasp",
       [
        0,
        2
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       0,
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
     "goc": "t2.l6",
     "do": [
      [
       "pose",
       "lichnho",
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
       0.5264,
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
     "object1"
    ]
   ]
  },
  {
   "zone": "b",
   "title": "Bốn căn phòng, bốn cánh cửa",
   "light": "day",
   "travelMs": 4810,
   "camera": {
    "target": [
     0,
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
     0,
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
    "dau": {
     "x": 2.06,
     "z": -0.47,
     "yaw": -20.6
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
     "ship1"
    ],
    [
     "hide",
     "object2"
    ],
    [
     "hide",
     "ship2"
    ],
    [
     "hide",
     "map"
    ],
    [
     "show",
     "object3"
    ],
    [
     "show",
     "ship3"
    ]
   ],
   "cham": [
    {
     "goc": "t3.c1",
     "at": "lichnho",
     "d": [
      0,
      0.5,
      0
     ]
    },
    {
     "goc": "t3.c2",
     "at": "dau",
     "d": [
      0,
      0.5,
      0
     ]
    },
    {
     "goc": "t3.c3",
     "at": "com",
     "d": [
      0,
      0.5,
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
       "lichnho",
       "gasp",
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
      ],
      [
       "put",
       "ship3",
       [
        -1.52,
        1.49,
        -1.6
       ],
       null,
       0,
       0
      ],
      [
       "put",
       "ship3",
       [
        -0.38,
        1.62,
        -1.4
       ],
       null,
       1280,
       0.26
      ]
     ]
    },
    {
     "goc": "t3.l2",
     "do": [
      [
       "pose",
       "lichnho",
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
      ]
     ],
     "focus": {
      "target": [
       0,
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
     "goc": "t3.l3",
     "do": [
      [
       "pose",
       "com",
       "gasp",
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
      ]
     ],
     "focus": {
      "target": [
       -0.5264,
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
     "goc": "t3.l4",
     "do": [
      [
       "pose",
       "lichnho",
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
      ]
     ]
    },
    {
     "goc": "t3.l5",
     "do": [
      [
       "pose",
       "dau",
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
       1.1124,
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
     "object2"
    ]
   ]
  },
  {
   "zone": "c",
   "title": "Nhanh rồi chậm",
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
     "ship1"
    ],
    [
     "hide",
     "object2"
    ],
    [
     "hide",
     "ship2"
    ],
    [
     "hide",
     "map"
    ],
    [
     "hide",
     "object3"
    ],
    [
     "hide",
     "ship3"
    ],
    [
     "show",
     "object4"
    ],
    [
     "show",
     "ship4"
    ]
   ],
   "cham": [
    {
     "goc": "t4.c1",
     "at": "lichnho",
     "d": [
      0,
      0.5,
      0
     ]
    },
    {
     "goc": "t4.c2",
     "at": "minh",
     "d": [
      0,
      0.5,
      0
     ]
    },
    {
     "goc": "t4.c3",
     "at": "object4",
     "d": [
      0,
      0.13,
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
      ],
      [
       "put",
       "ship4",
       [
        10.48,
        1.49,
        -1.6
       ],
       null,
       0,
       0
      ],
      [
       "put",
       "ship4",
       [
        11.62,
        1.62,
        -1.4
       ],
       null,
       1280,
       0.26
      ]
     ]
    },
    {
     "goc": "t4.l2",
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
       "delay",
       0,
       [
        "size",
        "object4",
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
        "object4",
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
        "object4",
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
        "object4",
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
        "object4",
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
        "object4",
        1,
        380,
        1.13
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
       "minh",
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
     },
     "interactive": {
      "type": "pick",
      "hint": "Vừa chạy xong, làm gì cho tim đập chậm lại?",
      "options": [
       "Chạy tiếp",
       "Ngồi nghỉ"
      ],
      "answer": 1,
      "doneText": "Ngồi nghỉ!",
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
       "com",
       "holdShow",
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
     "goc": "t4.l6",
     "do": [
      [
       "pose",
       "lichnho",
       "wave",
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
    ]
   ]
  },
  {
   "zone": "a",
   "title": "Tim khoẻ nhờ vận động",
   "light": "golden",
   "travelMs": 6400,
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
    "dau": {
     "x": -9.94,
     "z": -0.47,
     "yaw": -20.6
    },
    "minh": {
     "x": -14.07,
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
     "ship1"
    ],
    [
     "hide",
     "object2"
    ],
    [
     "hide",
     "ship2"
    ],
    [
     "hide",
     "map"
    ],
    [
     "hide",
     "object3"
    ],
    [
     "hide",
     "ship3"
    ],
    [
     "hide",
     "object4"
    ],
    [
     "hide",
     "ship4"
    ],
    [
     "hide",
     "side4"
    ],
    [
     "show",
     "object5"
    ],
    [
     "show",
     "ship5"
    ]
   ],
   "cham": [
    {
     "goc": "t5.c1",
     "at": "dau",
     "d": [
      0,
      0.5,
      0
     ]
    },
    {
     "goc": "t5.c2",
     "at": "minh",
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
       "com",
       "reachTouch",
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
       "ship5",
       [
        -13.52,
        1.49,
        -1.6
       ],
       null,
       0,
       0
      ],
      [
       "put",
       "ship5",
       [
        -12.38,
        1.62,
        -1.4
       ],
       null,
       1280,
       0.26
      ]
     ]
    },
    {
     "goc": "t5.l2",
     "do": [
      [
       "pose",
       "lichnho",
       "pointAt",
       [
        -12,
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
      ],
      [
       "hide",
       "ship5"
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
     "goc": "t5.l3",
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
     "goc": "t5.l4",
     "do": [
      [
       "pose",
       "dau",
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
     "goc": "t5.l5",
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
     "goc": "t5.l6",
     "do": [
      [
       "pose",
       "lichnho",
       "reachTouch",
       [
        -12,
        2
       ],
       true
      ],
      [
       "put",
       "page5",
       [
        -12,
        0.95,
        -0.61
       ],
       null,
       0,
       0
      ],
      [
       "put",
       "page5",
       [
        -9.4,
        1.96,
        -1.18
       ],
       null,
       2160,
       0.43
      ]
     ],
     "focus": {
      "target": [
       -11.4736,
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
        -12,
        2
       ],
       true
      ],
      [
       "pose",
       "lichnho",
       "wave",
       [
        -12,
        2
       ],
       true
      ],
      [
       "emit",
       "confetti",
       [
        -12,
        1.66,
        -0.74
       ],
       {
        "n": 27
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
